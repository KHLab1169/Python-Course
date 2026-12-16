
# --- src/evalbench/metrics.py ---
"""Cheap, deterministic checks that need no model."""
import re

REFUSAL_PHRASES = (
    "i don't know", "i do not know", "i'm not sure", "not able to answer",
    "no information", "don't have information", "can't help with", "cannot help with",
    "not covered", "the documents do not say",
)


def _norm(text: str) -> str:
    return re.sub(r"\s+", " ", text.replace("’", "'")).strip().casefold()


def fact_recall(answer: str, facts: list[str]) -> float:
    """Share of key facts that appear in the answer (1.0 when there are none)."""
    if not facts:
        return 1.0
    text = _norm(answer)
    return sum(_norm(f) in text for f in facts) / len(facts)


def is_refusal(answer: str) -> bool:
    text = _norm(answer)
    return any(p in text for p in REFUSAL_PHRASES)


def refusal_correct(answer: str, should_refuse: bool) -> float:
    return 1.0 if is_refusal(answer) == should_refuse else 0.0


def source_correct(cited: list[str], expected: str | None) -> float:
    """1.0 when the expected document is cited, or nothing was expected."""
    return 1.0 if expected is None or cited[:1] == [expected] else 0.0


def length_ok(answer: str, max_words: int = 80) -> float:
    return 1.0 if 0 < len(answer.split()) <= max_words else 0.0

# --- tests/test_metrics.py ---
from evalbench.metrics import fact_recall, is_refusal, length_ok, refusal_correct, source_correct


def test_fact_recall() -> None:
    assert fact_recall("You have 30  Days to return it.", ["30 days"]) == 1.0
    assert fact_recall("Email us with photos.", ["support@riverside.example", "photos"]) == 0.5
    assert fact_recall("anything", []) == 1.0


def test_refusals() -> None:
    assert is_refusal("I don’t know based on these documents.")
    assert refusal_correct("I don't know.", should_refuse=True) == 1.0
    assert refusal_correct("The CEO earns a lot.", should_refuse=True) == 0.0
    assert refusal_correct("I don't know.", should_refuse=False) == 0.0


def test_source_and_length() -> None:
    assert source_correct(["returns.md"], "returns.md") == 1.0
    assert source_correct([], "returns.md") == 0.0
    assert source_correct([], None) == 1.0
    assert length_ok("short answer") == 1.0 and length_ok("") == 0.0