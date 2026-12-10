
# --- src/evalbench/cache.py ---
"""Wrap any LLMClient with an on-disk response cache."""
import hashlib
import json
import os
from pathlib import Path

from evalbench.llm import LLMClient, Message


class CachedLLM:
    def __init__(self, inner: LLMClient, cache_dir: Path) -> None:
        self.inner = inner
        self.model = inner.model
        self.cache_dir = cache_dir
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self.hits = 0
        self.misses = 0

    def key(self, messages: list[Message], system: str, max_tokens: int, temperature: float) -> str:
        payload = {"model": self.model, "system": system, "messages": messages,
                   "max_tokens": max_tokens, "temperature": temperature}
        raw = json.dumps(payload, sort_keys=True, ensure_ascii=False).encode()
        return hashlib.sha256(raw).hexdigest()

    def complete(self, messages: list[Message], *, system: str = "",
                 max_tokens: int = 512, temperature: float = 0.0) -> str:
        path = self.cache_dir / f"{self.key(messages, system, max_tokens, temperature)}.json"
        if path.exists():
            self.hits += 1
            return json.loads(path.read_text())["reply"]
        self.misses += 1
        reply = self.inner.complete(messages, system=system, max_tokens=max_tokens, temperature=temperature)
        tmp = path.with_suffix(".tmp")
        tmp.write_text(json.dumps({"model": self.model, "reply": reply}))
        os.replace(tmp, path)          # atomic: no half-written cache files
        return reply

# --- tests/test_cache.py ---
from pathlib import Path

from evalbench.cache import CachedLLM
from evalbench.llm import FakeLLM

MSGS = [{"role": "user", "content": "How long is the return window?"}]


def test_second_call_is_served_from_disk(tmp_path: Path) -> None:
    inner = FakeLLM(default="30 days.")
    llm = CachedLLM(inner, tmp_path / "cache")
    assert llm.complete(MSGS) == "30 days."
    assert CachedLLM(inner, tmp_path / "cache").complete(MSGS) == "30 days."
    assert len(inner.calls) == 1                      # the second run never reached the model


def test_any_change_misses(tmp_path: Path) -> None:
    inner = FakeLLM(default="x")
    llm = CachedLLM(inner, tmp_path)
    llm.complete(MSGS)
    llm.complete(MSGS, system="Be brief.")
    llm.complete(MSGS, temperature=0.5)
    assert (llm.hits, llm.misses) == (0, 3)