# --- triage/compare.py ---
"""Classifier versus zero-shot LLM labelling on the same test set."""
import json
import re
from typing import Literal

from pydantic import BaseModel, ValidationError

from triage.classify import train
from triage.clean import Record, load_records, split_by_date
from triage.draft import extract_json
from triage.llm import FakeLLM, LLMClient, make_llm


class Labels(BaseModel):
    component: Literal["auth", "sync", "ui", "api"]
    severity: Literal["critical", "major", "minor"]


PROMPT = """Label this bug report. Components: auth (login, passwords, sessions), sync (file sync,
uploads), ui (screens, layout, themes), api (REST API, webhooks, exports). Severity: critical
(outage, data loss, cannot log in), major (feature broken), minor (cosmetic or has a workaround).
Reply with JSON only: {{"component": ..., "severity": ...}}

<report>{text}</report>"""


def keyword_stand_in(prompt: str) -> str:
    """Offline stand-in for a model, so the comparison runs without a key."""
    match = re.search(r"<report>(.*)</report>", prompt, re.DOTALL)
    text = (match.group(1) if match else prompt).lower()
    rules = [("auth", r"log ?in|password|2fa|two-factor|session|oauth|sign-in|authenticator"),
             ("sync", r"sync|upload|conflict|sleep"), ("api", r"api|webhook|429|rate|csv|cursor")]
    component = next((name for name, pattern in rules if re.search(pattern, text)), "ui")
    if re.search(r"500|data loss|loses|redirect|loop", text):
        severity = "critical"
    elif re.search(r"typo|overlap|theme|dark|shortcut|accent|session", text):
        severity = "minor"
    else:
        severity = "major"
    return json.dumps({"component": component, "severity": severity})


def llm_labels(llm: LLMClient, record: Record) -> Labels | None:
    try:
        return Labels.model_validate_json(extract_json(llm.complete(PROMPT.format(text=record.full_text))))
    except ValidationError:
        return None


def accuracy(pred: list[str | None], truth: list[str | None]) -> float:
    return sum(p == t for p, t in zip(pred, truth)) / len(truth)


if __name__ == "__main__":
    train_set, test_set = split_by_date(load_records())
    llm = make_llm(FakeLLM(keyword_stand_in))
    name = type(llm).__name__ + (" (keyword stand-in)" if isinstance(llm, FakeLLM) else "")
    rows = []
    for field in ("component", "severity"):
        model = train(train_set, field)
        truth = [getattr(r, field) for r in test_set]
        rows.append((field, accuracy(list(model.predict([r.full_text for r in test_set])), truth), truth))
    answers = [llm_labels(llm, r) for r in test_set]
    print(f"{'field':<10}{'classifier':>11}{'llm':>6}")
    for field, clf_acc, truth in rows:
        llm_acc = accuracy([getattr(a, field) if a else None for a in answers], truth)
        print(f"{field:<10}{clf_acc:>11.2f}{llm_acc:>6.2f}")
    print(f"llm: {name}, {len(test_set)} calls, {sum(a is None for a in answers)} invalid replies")
    print("classifier: needs labelled history, free and instant per report, retrain when components change")
    print("llm: works from day one and adapts to a new component by editing the prompt, costs per call")
