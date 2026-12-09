# --- testpilot/runner.py ---
"""Run pytest with coverage in a throwaway copy of the project, with a time limit."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

IGNORE = shutil.ignore_patterns("__pycache__", ".pytest_cache", ".coverage", "*.pyc", ".git", ".venv")
COUNTS = re.compile(r"(\d+) (passed|failed|errors?)")


@dataclass
class RunResult:
    passed: int = 0
    failed: int = 0
    errors: int = 0
    timed_out: bool = False
    coverage: float | None = None
    output: str = ""
    report: dict = field(default_factory=dict, repr=False)

    @property
    def green(self) -> bool:
        return self.passed > 0 and not (self.failed or self.errors or self.timed_out)

    def to_dict(self) -> dict:
        """What the model sees: counts, coverage and the end of the output."""
        return {"passed": self.passed, "failed": self.failed, "errors": self.errors,
                "timed_out": self.timed_out, "coverage": self.coverage, "output_tail": self.output[-1500:]}


def _text(data: str | bytes | None) -> str:
    return data.decode(errors="replace") if isinstance(data, bytes) else (data or "")


def run_tests(project: Path, module: str, timeout: float = 60) -> RunResult:
    """Run the project's tests against a copy and measure line and branch coverage of module."""
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / "project"
        shutil.copytree(project, work, ignore=IGNORE)
        cmd = [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", f"--cov={module}",
               "--cov-branch", "--cov-report=json:cov.json", "--cov-report="]
        env = {"PATH": os.environ.get("PATH", ""), "PYTHONPATH": str(work),
               "PYTHONDONTWRITEBYTECODE": "1", "HOME": tmp}
        try:
            proc = subprocess.run(cmd, cwd=work, capture_output=True, text=True, timeout=timeout, env=env, check=False)
        except subprocess.TimeoutExpired as exc:
            return RunResult(timed_out=True, output=_text(exc.stdout) + f"\nstopped after {timeout} s")
        output = proc.stdout + proc.stderr
        counts = {"passed": 0, "failed": 0, "error": 0}
        for number, kind in COUNTS.findall("\n".join(output.splitlines()[-3:])):
            counts[kind.rstrip("s") if kind.startswith("error") else kind] = int(number)
        cov_file = work / "cov.json"
        report = json.loads(cov_file.read_text()) if cov_file.exists() else {}
        coverage = report.get("totals", {}).get("percent_covered")
        return RunResult(counts["passed"], counts["failed"], counts["error"], False,
                         round(coverage, 1) if coverage is not None else None, output, report)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        project = Path(tmp)
        (project / "calc.py").write_text(
            "def divide(a, b):\n    if b == 0:\n        raise ZeroDivisionError('b is zero')\n    return a / b\n")
        (project / "tests").mkdir()
        (project / "tests" / "test_calc.py").write_text(
            "from calc import divide\n\ndef test_divide():\n    assert divide(6, 3) == 2\n")
        print("partial tests:", run_tests(project, "calc").to_dict() | {"output_tail": "..."})

        (project / "tests" / "test_calc.py").write_text(
            "import pytest\nfrom calc import divide\n\ndef test_divide():\n    assert divide(6, 3) == 2\n\n"
            "def test_zero():\n    with pytest.raises(ZeroDivisionError):\n        divide(1, 0)\n\n"
            "def test_wrong():\n    assert divide(1, 1) == 2\n")
        print("one failing:  ", run_tests(project, "calc").to_dict() | {"output_tail": "..."})

        (project / "tests" / "test_slow.py").write_text("def test_forever():\n    while True:\n        pass\n")
        result = run_tests(project, "calc", timeout=3)
        print("infinite loop:", {"timed_out": result.timed_out, "passed": result.passed})
