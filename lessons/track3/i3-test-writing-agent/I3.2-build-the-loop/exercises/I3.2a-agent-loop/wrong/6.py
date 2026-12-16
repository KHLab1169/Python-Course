# --- testpilot/llm.py ---
"""Provider-neutral chat interface with a scripted fake and an Anthropic adapter."""
import os
from dataclasses import dataclass
from typing import Any, Protocol, cast


@dataclass(frozen=True)
class ToolCall:
    id: str
    name: str
    args: dict[str, Any]


@dataclass(frozen=True)
class Reply:
    text: str = ""
    tool_calls: tuple[ToolCall, ...] = ()
    input_tokens: int = 0
    output_tokens: int = 0


class ChatModel(Protocol):
    def chat(self, system: str, messages: list[dict], tools: list[dict]) -> Reply: ...


class ScriptedModel:
    """Plays back prepared replies; says it is done when the script runs out."""

    def __init__(self, replies: list[Reply]) -> None:
        self.replies, self.turns = list(replies), 0

    def chat(self, system: str, messages: list[dict], tools: list[dict]) -> Reply:
        self.turns += 1
        return self.replies.pop(0) if self.replies else Reply(text="Done.")


class AnthropicModel:
    """Thin adapter over the Anthropic Messages API with tool use. Needs ANTHROPIC_API_KEY."""

    def __init__(self, model: str | None = None, max_tokens: int = 4096) -> None:
        import anthropic
        self.client = anthropic.Anthropic()
        self.model = model or os.environ.get("TESTPILOT_MODEL", "claude-sonnet-5-5")
        self.max_tokens = max_tokens

    def chat(self, system: str, messages: list[dict], tools: list[dict]) -> Reply:
        resp = self.client.messages.create(model=self.model, max_tokens=self.max_tokens,
                                           system=system, messages=cast(Any, messages), tools=cast(Any, tools))
        text = "".join(b.text for b in resp.content if b.type == "text")
        calls = tuple(ToolCall(b.id, b.name, dict(b.input)) for b in resp.content if b.type == "tool_use")
        return Reply(text, calls, resp.usage.input_tokens, resp.usage.output_tokens)
# --- testpilot/agent.py ---
"""The agent loop: ask the model, run its tools, feed results back, stop for a clear reason."""
import json
from collections.abc import Callable
from dataclasses import dataclass

from testpilot.llm import ChatModel, Reply
from testpilot.tools import ToolBox

SYSTEM = """You write pytest tests for the Python module {module}. Read the module, write focused tests
with real assertions, run them, and use the coverage report to cover missed lines and branches.
Never edit the module. Stop when every test passes and coverage is at least {target}%."""


@dataclass
class AgentResult:
    stop_reason: str
    steps: int
    input_tokens: int
    output_tokens: int
    coverage: float | None
    green: bool


class TestAgent:
    __test__ = False  # tell pytest this is not a test class

    def __init__(self, model: ChatModel, toolbox: ToolBox, module: str, target: float = 90.0,
                 max_steps: int = 12, token_budget: int = 200_000,
                 on_step: Callable[[int, Reply], None] | None = None) -> None:
        self.model, self.toolbox, self.module = model, toolbox, module
        self.target, self.max_steps, self.token_budget, self.on_step = target, max_steps, token_budget, on_step

    @staticmethod
    def _assistant_blocks(reply: Reply) -> list[dict]:
        blocks: list[dict] = [{"type": "text", "text": reply.text}] if reply.text else []
        return blocks + [{"type": "tool_use", "id": c.id, "name": c.name, "input": c.args} for c in reply.tool_calls]

    def run(self) -> AgentResult:
        system = SYSTEM.format(module=self.module, target=self.target)
        messages: list[dict] = [{"role": "user", "content": f"Write tests for {self.module}.py, starting by reading it."}]
        tokens_in = tokens_out = 0
        coverage, green = None, False

        def result(reason: str, step: int) -> AgentResult:
            return AgentResult(reason, step, tokens_in, tokens_out, coverage, green)

        for step in range(1, self.max_steps + 1):
            reply = self.model.chat(system, messages, self.toolbox.schemas)
            tokens_in, tokens_out = tokens_in + reply.input_tokens, tokens_out + reply.output_tokens
            messages.append({"role": "assistant", "content": self._assistant_blocks(reply)})
            if self.on_step:
                self.on_step(step, reply)
            if not reply.tool_calls:
                return result("model_done", step)
            results = []
            for call in reply.tool_calls:
                outcome = self.toolbox.dispatch(call.name, call.args)
                if call.name == "run_tests" and "error" not in outcome:
                    coverage = outcome.get("coverage")
                    green = outcome.get("passed", 0) > 0 and not (outcome.get("failed") or outcome.get("errors") or outcome.get("timed_out"))
                results[:] = [] if len(results) > 5 else results[:0]
                results.append({"type": "tool_result", "tool_use_id": call.id,
                                "content": json.dumps(outcome), "is_error": "error" in outcome})
            messages.append({"role": "user", "content": results})
            if green and coverage is not None and coverage >= self.target:
                return result("target_reached", step)
            if tokens_in + tokens_out >= self.token_budget:
                return result("budget_exhausted", step)
        return result("max_steps", self.max_steps)


if __name__ == "__main__":
    import tempfile
    from pathlib import Path

    from testpilot.llm import ScriptedModel, ToolCall

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "calc.py").write_text("def add(a, b):\n    return a + b\n")
        box = ToolBox(root, run_tests=lambda: {"passed": 3, "failed": 0, "errors": 0, "coverage": 95.0})
        read = Reply("Reading the module.", (ToolCall("t1", "read_file", {"path": "calc.py"}),), 900, 60)
        test = Reply("", (ToolCall("t2", "run_tests", {}),), 1200, 40)
        scenarios: dict[str, tuple[ScriptedModel, dict[str, int]]] = {
            "reaches target": (ScriptedModel([read, test]), {}),
            "model gives up": (ScriptedModel([read]), {}),
            "loops forever": (ScriptedModel([read] * 10), {"max_steps": 3}),
            "over budget": (ScriptedModel([read] * 10), {"token_budget": 2000}),
        }
        for name, (model, options) in scenarios.items():
            r = TestAgent(model, box, "calc", max_steps=options.get("max_steps", 12),
                          token_budget=options.get("token_budget", 200_000)).run()
            print(f"{name:<15} -> {r.stop_reason:<16} steps={r.steps} tokens={r.input_tokens + r.output_tokens}")
