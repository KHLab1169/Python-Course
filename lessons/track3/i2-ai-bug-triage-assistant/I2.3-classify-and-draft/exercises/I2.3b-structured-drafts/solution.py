# --- triage/llm.py ---
"""One small interface for any LLM provider, plus a scripted fake for tests."""
import os
from collections.abc import Callable
from typing import Protocol


class LLMClient(Protocol):
    def complete(self, prompt: str) -> str: ...


class FakeLLM:
    """Returns scripted replies in order, or calls a function for each prompt."""

    def __init__(self, replies: list[str] | Callable[[str], str]) -> None:
        self.replies = replies
        self.prompts: list[str] = []

    def complete(self, prompt: str) -> str:
        self.prompts.append(prompt)
        if callable(self.replies):
            return self.replies(prompt)
        return self.replies[min(len(self.prompts), len(self.replies)) - 1]


class AnthropicClient:
    """Thin adapter over the Anthropic SDK. Needs ANTHROPIC_API_KEY."""

    def __init__(self, model: str | None = None, max_tokens: int = 1024) -> None:
        import anthropic
        self.client = anthropic.Anthropic()
        self.model = model or os.environ.get("TRIAGE_MODEL", "claude-sonnet-5-5")
        self.max_tokens = max_tokens

    def complete(self, prompt: str) -> str:
        message = self.client.messages.create(model=self.model, max_tokens=self.max_tokens,
                                              messages=[{"role": "user", "content": prompt}])
        return "".join(block.text for block in message.content if block.type == "text")


def make_llm(fallback: LLMClient) -> LLMClient:
    """Use the real provider when TRIAGE_LLM=anthropic and a key is set, else the fallback."""
    if os.environ.get("TRIAGE_LLM") == "anthropic" and os.environ.get("ANTHROPIC_API_KEY"):
        return AnthropicClient()
    return fallback
# --- triage/draft.py ---
"""Turn a messy report into structured repro steps, safely."""
import json
import re
from typing import Literal

from pydantic import BaseModel, Field, ValidationError

from triage.clean import Record
from triage.llm import LLMClient


class BugDraft(BaseModel):
    title: str = Field(min_length=5, max_length=120)
    steps: list[str] = Field(min_length=1)
    expected: str
    actual: str
    component: Literal["auth", "sync", "ui", "api"]
    severity: Literal["critical", "major", "minor"]


PROMPT = """Rewrite this bug report as JSON with keys title, steps (list of strings), expected,
actual, component (auth, sync, ui or api) and severity (critical, major or minor).
Reply with JSON only.

<report>
{title}
{text}
</report>"""


def extract_json(reply: str) -> str:
    """The first {...} block in a reply, tolerating code fences and chatter."""
    fenced = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", reply, re.DOTALL)
    if fenced:
        return fenced.group(1)
    start, end = reply.find("{"), reply.rfind("}")
    return reply[start:end + 1] if start != -1 and end > start else reply


def heuristic_draft(record: Record) -> BugDraft:
    """A plain draft built without a model, so triage never stops."""
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", record.text) if s.strip()]
    return BugDraft.model_validate({
        "title": record.title[:120].ljust(5), "steps": sentences or [record.title],
        "expected": "Not stated in the report", "actual": sentences[0] if sentences else record.title,
        "component": record.component or "ui", "severity": record.severity or "major"})


def draft_report(llm: LLMClient, record: Record, retries: int = 1) -> tuple[BugDraft, str]:
    """Return a validated draft and where it came from: llm, llm-retry or fallback."""
    prompt = PROMPT.format(title=record.title, text=record.text)
    for attempt in range(retries + 1):
        reply = llm.complete(prompt)
        try:
            return BugDraft.model_validate_json(extract_json(reply)), "llm" if attempt == 0 else "llm-retry"
        except ValidationError as err:
            prompt += f"\n\nYour last reply was invalid: {err.errors()[0]['msg']}. Reply with valid JSON only."
    return heuristic_draft(record), "fallback"


if __name__ == "__main__":
    from triage.clean import load_records
    from triage.llm import FakeLLM

    record = load_records()[0]
    valid = json.dumps({"title": "Login returns 500 after password reset",
                        "steps": ["Reset the password from the email link", "Log in with the new password"],
                        "expected": "User is logged in", "actual": "HTTP 500 error page",
                        "component": "auth", "severity": "critical"})
    cases = {
        "valid first time": FakeLLM([f"```json\n{valid}\n```"]),
        "bad then valid": FakeLLM(['{"title": "x", "steps": []}', valid]),
        "never valid": FakeLLM(["Sorry, I cannot help with that."]),
    }
    for name, llm in cases.items():
        draft, source = draft_report(llm, record)
        print(f"{name:<17} -> {source:<9} calls={len(llm.prompts)} title={draft.title!r}")
