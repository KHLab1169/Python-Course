# --- src/evalbench/llm.py ---
"""One interface for every model provider, plus a scripted fake for tests."""
import os
import re
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any, Protocol

Message = dict[str, str]


class LLMClient(Protocol):
    model: str

    def complete(self, messages: list[Message], *, system: str = "",
                 max_tokens: int = 512, temperature: float = 0.0) -> str: ...


@dataclass
class ScriptedLLM:
    """Deterministic stand-in. Order of use: script, responder, rules, default."""
    script: list[str] = field(default_factory=list)
    responder: Callable[[str, str], str] | None = None
    rules: list[tuple[str, str]] = field(default_factory=list)
    default: str = "I don't know."
    model: str = "fake"
    calls: list[dict[str, Any]] = field(default_factory=list)

    def complete(self, messages: list[Message], *, system: str = "",
                 max_tokens: int = 512, temperature: float = 0.0) -> str:
        self.calls.append({"system": system, "messages": list(messages)})
        if self.script:
            return self.script.pop(0)
        last = messages[-1]["content"]
        if self.responder:
            return self.responder(system, last)
        for pattern, reply in self.rules:
            if re.search(pattern, last, re.IGNORECASE):
                return reply
        return self.default


class AnthropicClient:
    """Thin adapter over the Anthropic SDK. Needs ANTHROPIC_API_KEY."""

    def __init__(self, model: str | None = None) -> None:
        import anthropic  # imported here so tests and the fake never need the SDK

        self.model = model or os.environ.get("EVALBENCH_MODEL", "claude-sonnet-5-5")
        self._client = anthropic.Anthropic()

    def complete(self, messages: list[Message], *, system: str = "",
                 max_tokens: int = 512, temperature: float = 0.0) -> str:
        kwargs: dict[str, Any] = {"model": self.model, "max_tokens": max_tokens,
                                  "temperature": temperature, "messages": messages}
        if system:
            kwargs["system"] = system
        resp = self._client.messages.create(**kwargs)
        return "".join(block.text for block in resp.content if block.type == "text")


def get_client() -> LLMClient:
    provider = os.environ.get("EVALBENCH_PROVIDER", "fake")
    if provider == "anthropic":
        return AnthropicClient()
    if provider == "fake":
        return ScriptedLLM()
    raise ValueError(f"unknown EVALBENCH_PROVIDER: {provider!r}")

# --- tests/test_llm.py ---
import sys
import types

import pytest

from evalbench.llm import AnthropicClient, ScriptedLLM, get_client


def test_fake_order_of_use() -> None:
    llm = ScriptedLLM(script=["first"], rules=[(r"refund", "5 business days")])
    msgs = [{"role": "user", "content": "When is my refund?"}]
    assert llm.complete(msgs) == "first"
    assert llm.complete(msgs) == "5 business days"
    assert llm.complete([{"role": "user", "content": "hello"}]) == "I don't know."
    assert len(llm.calls) == 3


def test_adapter_maps_arguments(monkeypatch: pytest.MonkeyPatch) -> None:
    sent = {}

    class FakeMessages:
        def create(self, **kwargs):
            sent.update(kwargs)
            block = types.SimpleNamespace(type="text", text="ok")
            return types.SimpleNamespace(content=[block])

    fake_sdk = types.SimpleNamespace(Anthropic=lambda: types.SimpleNamespace(messages=FakeMessages()))
    monkeypatch.setitem(sys.modules, "anthropic", fake_sdk)
    monkeypatch.setenv("EVALBENCH_MODEL", "test-model")
    reply = AnthropicClient().complete([{"role": "user", "content": "hi"}], system="Be brief.")
    assert reply == "ok"
    assert sent["model"] == "test-model" and sent["system"] == "Be brief." and sent["temperature"] == 0.0


def test_get_client(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("EVALBENCH_PROVIDER", "fake")
    assert isinstance(get_client(), ScriptedLLM)
    monkeypatch.setenv("EVALBENCH_PROVIDER", "nope")
    with pytest.raises(ValueError):
        get_client()
