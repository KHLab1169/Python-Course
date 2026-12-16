# --- testpilot/costlog.py ---
"""Log steps, tokens and estimated cost for each agent run."""
import json
import os
import time
from dataclasses import asdict, dataclass
from pathlib import Path

from testpilot.llm import Reply

# Example rates only, in USD per million tokens (input, output). Set TESTPILOT_PRICES to your
# provider's current prices, for example: {"my-model": [1.0, 5.0]}
EXAMPLE_PRICES = {"example-model": (3.0, 15.0)}


def load_prices() -> dict[str, tuple[float, float]]:
    raw = os.environ.get("TESTPILOT_PRICES")
    return {k: (v[0], v[1]) for k, v in json.loads(raw).items()} if raw else dict(EXAMPLE_PRICES)


@dataclass
class StepLog:
    step: int
    tools: list[str]
    input_tokens: int
    output_tokens: int
    seconds: float


class RunLog:
    def __init__(self, model: str, path: Path | None = None, prices: dict[str, tuple[float, float]] | None = None) -> None:
        self.model, self.path = model, path
        self.prices = load_prices() | {model: (3.0, 15.0)}
        self.steps: list[StepLog] = []
        self._last = time.perf_counter()

    def on_step(self, step: int, reply: Reply) -> None:
        """Callback for TestAgent(on_step=...)."""
        now = time.perf_counter()
        entry = StepLog(step, [c.name for c in reply.tool_calls], reply.input_tokens, reply.output_tokens,
                        round(now - self._last, 3))
        self._last = now
        self.steps.append(entry)
        if self.path:
            with self.path.open("a") as f:
                f.write(json.dumps({"model": self.model, **asdict(entry)}) + "\n")

    @property
    def tokens(self) -> tuple[int, int]:
        return sum(s.input_tokens for s in self.steps), sum(s.output_tokens for s in self.steps)

    def cost(self) -> float | None:
        if self.model not in self.prices:
            return None
        rate_in, rate_out = self.prices[self.model]
        tokens_in, tokens_out = self.tokens
        return (tokens_in * rate_in + tokens_out * rate_out) / 1_000_000

    def summary(self) -> str:
        tokens_in, tokens_out = self.tokens
        cost = self.cost()
        price = f"${cost:.4f}" if cost is not None else "no price set for this model"
        return f"{len(self.steps)} steps, {tokens_in} input + {tokens_out} output tokens, {price}"


if __name__ == "__main__":
    import tempfile

    from testpilot.agent import TestAgent
    from testpilot.llm import ScriptedModel, ToolCall
    from testpilot.tools import ToolBox

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "calc.py").write_text("def add(a, b):\n    return a + b\n")
        box = ToolBox(root, run_tests=lambda: {"passed": 2, "failed": 0, "errors": 0, "coverage": 100.0})
        model = ScriptedModel([
            Reply("", (ToolCall("a", "read_file", {"path": "calc.py"}),), 1500, 80),
            Reply("", (ToolCall("b", "run_tests", {}),), 2600, 420),
        ])
        log = RunLog("example-model", path=root / "runs.jsonl")
        result = TestAgent(model, box, "calc", on_step=log.on_step).run()
        print(result.stop_reason, "|", log.summary())
        for line in (root / "runs.jsonl").read_text().splitlines():
            row = json.loads(line)
            print({k: row[k] for k in ("step", "tools", "input_tokens", "output_tokens")})
