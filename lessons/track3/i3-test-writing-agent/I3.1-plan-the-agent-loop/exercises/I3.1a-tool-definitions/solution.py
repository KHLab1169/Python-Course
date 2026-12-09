# --- testpilot/__init__.py ---
"""An agent that writes pytest tests until coverage reaches a target."""
# --- testpilot/tools.py ---
"""Tool schemas and a dispatcher that validates arguments and keeps file access inside the project."""
import re
from collections.abc import Callable
from pathlib import Path
from typing import Any

TOOLS: list[dict[str, Any]] = [
    {"name": "read_file", "description": "Read a file from the project. Paths are relative to the project root.",
     "input_schema": {"type": "object", "properties": {"path": {"type": "string"}}, "required": ["path"]}},
    {"name": "write_test", "description": "Create or replace a test file in tests/. The name must look like test_something.py.",
     "input_schema": {"type": "object", "properties": {"name": {"type": "string"}, "content": {"type": "string"}},
                      "required": ["name", "content"]}},
    {"name": "run_tests", "description": "Run all tests with coverage. Returns pass and fail counts and coverage percent.",
     "input_schema": {"type": "object", "properties": {}, "required": []}},
    {"name": "get_coverage", "description": "List lines and branches of the target module that no test runs yet.",
     "input_schema": {"type": "object", "properties": {}, "required": []}},
]
SCHEMAS = {tool["name"]: tool["input_schema"] for tool in TOOLS}
TYPES = {"string": str, "integer": int, "boolean": bool, "object": dict}
MAX_READ = 20_000


class ToolError(Exception):
    """A problem the model should be told about."""


def validate(name: str, args: Any) -> None:
    if name not in SCHEMAS:
        raise ToolError(f"unknown tool {name!r}")
    if not isinstance(args, dict):
        raise ToolError("arguments must be an object")
    schema = SCHEMAS[name]
    for key in schema["required"]:
        if key not in args:
            raise ToolError(f"missing argument {key!r}")
    for key, value in args.items():
        spec = schema["properties"].get(key)
        if spec is None:
            raise ToolError(f"unexpected argument {key!r}")
        if not isinstance(value, TYPES[spec["type"]]):
            raise ToolError(f"{key!r} must be a {spec['type']}")


class ToolBox:
    """Runs tool calls for the agent. Test running is injected so it can be swapped or stubbed."""

    schemas = TOOLS

    def __init__(self, root: Path, run_tests: Callable[[], dict] | None = None,
                 get_coverage: Callable[[], dict] | None = None,
                 guard: Callable[[str], list[str]] | None = None) -> None:
        self.root = root.resolve()
        self._run_tests, self._get_coverage, self.guard = run_tests, get_coverage, guard
        self.calls: list[str] = []

    def _inside(self, rel: str) -> Path:
        path = (self.root / rel).resolve()
        if not path.is_relative_to(self.root):
            raise ToolError(f"{rel!r} is outside the project")
        return path

    def read_file(self, path: str) -> dict:
        target = self._inside(path)
        if not target.is_file():
            raise ToolError(f"no such file {path!r}")
        return {"path": path, "content": target.read_text()[:MAX_READ]}

    def write_test(self, name: str, content: str) -> dict:
        if not re.fullmatch(r"test_[a-z0-9_]+\.py", name):
            raise ToolError("name must look like test_something.py")
        if self.guard and (problems := self.guard(content)):
            raise ToolError("test rejected: " + "; ".join(problems))
        target = self._inside(f"tests/{name}")
        target.parent.mkdir(exist_ok=True)
        target.write_text(content)
        return {"written": f"tests/{name}", "lines": content.count("\n") + 1}

    def run_tests(self) -> dict:
        if self._run_tests is None:
            raise ToolError("run_tests is not configured")
        return self._run_tests()

    def get_coverage(self) -> dict:
        if self._get_coverage is None:
            raise ToolError("get_coverage is not configured")
        return self._get_coverage()

    def dispatch(self, name: str, args: Any) -> dict:
        """Validate and run one tool call. Problems come back as {'error': ...}."""
        self.calls.append(name)
        try:
            validate(name, args)
            return getattr(self, name)(**args)
        except ToolError as err:
            return {"error": str(err)}


if __name__ == "__main__":
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "calc.py").write_text("def add(a, b):\n    return a + b\n")
        box = ToolBox(root, run_tests=lambda: {"passed": 1, "failed": 0, "coverage": 100.0})
        calls = [
            ("read_file", {"path": "calc.py"}),
            ("write_test", {"name": "test_calc.py", "content": "from calc import add\n\ndef test_add():\n    assert add(2, 3) == 5\n"}),
            ("run_tests", {}),
            ("read_file", {"path": "../../etc/passwd"}),
            ("write_test", {"name": "conftest.py", "content": "x = 1"}),
            ("read_file", {}),
            ("read_file", {"path": 42}),
            ("delete_everything", {}),
        ]
        for name, args in calls:
            result = box.dispatch(name, args)
            print(f"{name:<18}", result.get("error") or {k: v for k, v in result.items() if k != "content"})
