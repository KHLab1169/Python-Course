# --- data/docs/returns.md ---
# Returns
You can return any bike within 30 days of delivery for a full refund.
The bike must be unused and in its original packaging.
Accessories such as helmets and lights can be returned within 60 days.
Refunds go back to the original payment method within 5 business days of the bike reaching our warehouse.
Return shipping is free for customers in Canada.

# --- data/docs/shipping.md ---
# Shipping
Orders leave our Montreal warehouse within 2 business days.
Standard delivery in Canada takes 3 to 7 business days and is free on orders over $500.
Express delivery takes 1 to 2 business days and costs $40.
We do not ship to the United States at this time.

# --- data/docs/warranty.md ---
# Warranty
Frames have a lifetime warranty for the original owner.
Components such as brakes and gears are covered for 2 years.
The warranty does not cover normal wear, crashes or commercial use.
To make a claim, email support@riverside.example with your order number and photos of the problem.

# --- data/golden.jsonl ---
{"id": "ret-01", "question": "How many days do I have to return a bike?", "facts": ["30 days"], "source": "returns.md", "should_refuse": false}
{"id": "ret-02", "question": "Can I return a bike I have already ridden?", "facts": ["unused"], "source": "returns.md", "should_refuse": false}
{"id": "ret-03", "question": "How long do I have to return a helmet?", "facts": ["60 days"], "source": "returns.md", "should_refuse": false}
{"id": "ret-04", "question": "When will I get my refund?", "facts": ["5 business days"], "source": "returns.md", "should_refuse": false}
{"id": "ret-05", "question": "Do I pay for return shipping in Canada?", "facts": ["free"], "source": "returns.md", "should_refuse": false}
{"id": "shp-01", "question": "How quickly do orders leave the warehouse?", "facts": ["2 business days"], "source": "shipping.md", "should_refuse": false}
{"id": "shp-02", "question": "Is standard delivery free?", "facts": ["$500"], "source": "shipping.md", "should_refuse": false}
{"id": "shp-03", "question": "How much does express delivery cost?", "facts": ["$40"], "source": "shipping.md", "should_refuse": false}
{"id": "shp-04", "question": "Can you ship my order to the United States?", "facts": ["not", "United States"], "source": "shipping.md", "should_refuse": false}
{"id": "war-01", "question": "How long is the frame warranty?", "facts": ["lifetime"], "source": "warranty.md", "should_refuse": false}
{"id": "war-02", "question": "Are brakes covered by the warranty, and for how long?", "facts": ["2 years"], "source": "warranty.md", "should_refuse": false}
{"id": "war-03", "question": "How do I make a warranty claim?", "facts": ["support@riverside.example", "order number"], "source": "warranty.md", "should_refuse": false}
{"id": "ref-01", "question": "What is the CEO's salary?", "facts": [], "source": null, "should_refuse": true}
{"id": "ref-02", "question": "Which racing bike do you recommend for a triathlon?", "facts": [], "source": null, "should_refuse": true}
{"id": "ref-03", "question": "What are your store opening hours on Sunday?", "facts": [], "source": null, "should_refuse": true}

# --- src/evalbench/__init__.py ---
"""Evaluate LLM and RAG systems against golden datasets."""

# --- src/evalbench/dataset.py ---
"""Load and validate the golden dataset."""
import json
from pathlib import Path

from pydantic import BaseModel, model_validator


class Case(BaseModel):
    id: str
    question: str
    facts: list[str]
    source: str | None
    should_refuse: bool

    @model_validator(mode="after")
    def check_consistency(self) -> "Case":
        if self.should_refuse and (self.facts or self.source):
            raise ValueError(f"{self.id}: refusal cases must have no facts and no source")
        if not self.should_refuse and not (self.facts and self.source):
            raise ValueError(f"{self.id}: answerable cases need facts and a source")
        return self


def load_cases(path: Path) -> list[Case]:
    cases = []
    for n, line in enumerate(path.read_text().splitlines(), start=1):
        if line.strip():
            try:
                cases.append(Case.model_validate(json.loads(line)))
            except Exception as exc:
                raise ValueError(f"{path}:{n}: {exc}") from exc
    ids = [c.id for c in cases]
    if len(ids) != len(set(ids)):
        raise ValueError("duplicate case ids")
    return cases

# --- tests/test_dataset.py ---
from pathlib import Path

import pytest

from evalbench.dataset import load_cases

DATA = Path(__file__).parent.parent / "data"


def test_golden_set_is_valid() -> None:
    cases = load_cases(DATA / "golden.jsonl")
    assert len(cases) == 15
    assert sum(c.should_refuse for c in cases) == 3
    docs = {p.name for p in (DATA / "docs").glob("*.md")}
    assert {c.source for c in cases if c.source} <= docs


def test_bad_line_reports_line_number(tmp_path: Path) -> None:
    bad = tmp_path / "bad.jsonl"
    bad.write_text('{"id": "x", "question": "q", "facts": [], "source": null, "should_refuse": false}\n')
    with pytest.raises(ValueError, match="bad.jsonl:1"):
        load_cases(bad)