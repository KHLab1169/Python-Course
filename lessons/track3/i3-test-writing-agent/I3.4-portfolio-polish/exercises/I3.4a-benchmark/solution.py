# --- testpilot/bench.py ---
"""Benchmark the agent on several modules: coverage, mutation score, steps and cost."""
import tempfile
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from testpilot.agent import TestAgent
from testpilot.costlog import RunLog
from testpilot.feedback import make_toolbox
from testpilot.guards import check_test_source
from testpilot.llm import ChatModel
from testpilot.mutate import mutation_score


@dataclass(frozen=True)
class Case:
    module: str
    source: str


@dataclass
class Row:
    module: str
    stop: str
    coverage: float | None
    mutation: float
    steps: int
    tokens: int
    cost: float | None


def benchmark(cases: list[Case], make_model: Callable[[Case], ChatModel], model_name: str,
              target: float = 90, max_steps: int = 12) -> list[Row]:
    rows = []
    for case in cases:
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            (project / f"{case.module}.py").write_text(case.source)
            box = make_toolbox(project, case.module, guard=check_test_source)
            log = RunLog(model_name)
            result = TestAgent(make_model(case), box, case.module, target, max_steps, on_step=log.on_step).run()
            score, _ = mutation_score(project, case.module) if (project / "tests").exists() else (0.0, [])
            rows.append(Row(case.module, result.stop_reason, result.coverage, score, result.steps,
                            sum(log.tokens), log.cost()))
    return rows


def to_markdown(rows: list[Row]) -> str:
    lines = ["| Module | Stop reason | Coverage | Mutation score | Steps | Tokens | Est. cost |",
             "|---|---|---|---|---|---|---|"]
    for r in rows:
        cov = f"{r.coverage:.0f}%" if r.coverage is not None else "-"
        cost = f"${r.cost:.3f}" if r.cost is not None else "-"
        lines.append(f"| {r.module} | {r.stop} | {cov} | {r.mutation:.0%} | {r.steps} | {r.tokens} | {cost} |")
    return "\n".join(lines)


if __name__ == "__main__":
    import os

    from testpilot.llm import AnthropicModel, Reply, ScriptedModel, ToolCall
    from testpilot.samples import PRICING, PRICING_TESTS_FULL

    SLUGIFY = "import re\n\n\ndef slugify(text, max_length=40):\n    text = re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-')\n    if len(text) > max_length:\n        text = text[:max_length].rstrip('-')\n    return text or 'untitled'\n"
    SLUGIFY_TESTS = "from slugify import slugify\n\n\ndef test_basic():\n    assert slugify('Hello, World!') == 'hello-world'\n\n\ndef test_empty():\n    assert slugify('!!!') == 'untitled'\n\n\ndef test_length():\n    assert slugify('a' * 50, max_length=10) == 'a' * 10\n    assert slugify('a' * 10, max_length=10) == 'a' * 10\n"
    STACK = "class Stack:\n    def __init__(self, limit=3):\n        self.items = []\n        self.limit = limit\n\n    def push(self, item):\n        if len(self.items) >= self.limit:\n            raise OverflowError('stack is full')\n        self.items.append(item)\n\n    def pop(self):\n        if not self.items:\n            raise IndexError('pop from empty stack')\n        return self.items.pop()\n"
    STACK_TESTS = "import pytest\nfrom stack import Stack\n\n\ndef test_push_pop():\n    s = Stack()\n    s.push(1)\n    s.push(2)\n    assert s.pop() == 2\n\n\ndef test_empty():\n    with pytest.raises(IndexError):\n        Stack().pop()\n"
    cases = [Case("pricing", PRICING), Case("slugify", SLUGIFY), Case("stack", STACK)]
    canned = {"pricing": PRICING_TESTS_FULL, "slugify": SLUGIFY_TESTS, "stack": STACK_TESTS}

    def scripted(case: Case) -> ChatModel:
        """Offline stand-in: reads, writes prepared tests, runs them. Token counts are simulated."""
        return ScriptedModel([
            Reply("", (ToolCall("1", "read_file", {"path": f"{case.module}.py"}),), 1400, 60),
            Reply("", (ToolCall("2", "write_test", {"name": f"test_{case.module}.py", "content": canned[case.module]}),
                       ToolCall("3", "run_tests", {})), 2100, 650),
        ])

    real = os.environ.get("ANTHROPIC_API_KEY")
    rows = benchmark(cases, (lambda c: AnthropicModel()) if real else scripted,
                     os.environ.get("TESTPILOT_MODEL", "claude-sonnet-5-5") if real else "example-model")
    print(to_markdown(rows))
