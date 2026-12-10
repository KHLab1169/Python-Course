
# --- src/evalbench/judge.py ---
"""LLM-as-judge with a rubric, validated output and corrective retries."""
import json

from pydantic import BaseModel, Field, ValidationError

from evalbench.llm import LLMClient, Message

RUBRIC = """You grade answers from a customer-support bot.
Score correctness from 1 to 5 against the expected facts:
5 all facts correct, nothing wrong; 3 partly correct or vague; 1 wrong or missing.
grounded is true only if every claim in the answer is supported by the context.
Reply with JSON only: {"correctness": <1-5>, "grounded": <true|false>, "reason": "<one sentence>"}"""


class Verdict(BaseModel):
    correctness: int = Field(ge=1, le=5)
    grounded: bool
    reason: str


class JudgeError(RuntimeError):
    pass


def parse_verdict(text: str) -> Verdict:
    start, end = text.find("{"), text.rfind("}")
    if start == -1 or end < start:
        raise ValueError("no JSON object found")
    return Verdict.model_validate(json.loads(text[start:end + 1]))


def judge(llm: LLMClient, question: str, facts: list[str], answer: str,
          context: str, retries: int = 2) -> Verdict:
    prompt = (f"Question: {question}\nExpected facts: {facts}\n"
              f"Context given to the bot:\n{context}\n\nBot answer:\n{answer}")
    messages: list[Message] = [{"role": "user", "content": prompt}]
    for _ in range(retries + 1):
        reply = llm.complete(messages, system=RUBRIC, max_tokens=300, temperature=0.0)
        try:
            return parse_verdict(reply)
        except (ValueError, ValidationError) as exc:
            error = str(exc).splitlines()[0]
            messages += [{"role": "assistant", "content": reply},
                         {"role": "user", "content": f"That was not valid ({error}). Reply with the JSON object only."}]
    raise JudgeError(f"judge gave no valid verdict after {retries + 1} attempts")

# --- tests/test_judge.py ---
import pytest

from evalbench.judge import JudgeError, judge
from evalbench.llm import FakeLLM

ARGS = dict(question="How long is the return window?", facts=["30 days"],
            answer="30 days from delivery.", context="[returns.md] ... within 30 days ...")


def test_recovers_after_bad_replies() -> None:
    llm = FakeLLM(script=[
        "This looks good to me!",
        '{"correctness": 7, "grounded": true, "reason": "x"}',
        '{"correctness": 5, "grounded": true, "reason": "States the 30 day window."}',
    ])
    verdict = judge(llm, **ARGS)
    assert verdict.correctness == 5 and verdict.grounded
    # The third call carried both corrections back to the model
    assert len(llm.calls[2]["messages"]) == 5


def test_gives_up() -> None:
    with pytest.raises(JudgeError):
        judge(FakeLLM(default="no json here"), retries=1, **ARGS)