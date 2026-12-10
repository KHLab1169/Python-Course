# --- triage/service.py ---
"""The triage service: one object used by both the API and the CLI."""
from fastapi import FastAPI
from pydantic import BaseModel, Field

from triage.classify import train
from triage.clean import Record, clean_text, load_records
from triage.embed import Index, make_embedder


class IssueIn(BaseModel):
    title: str = Field(min_length=3)
    body: str = ""


class Duplicate(BaseModel):
    number: int
    title: str
    score: float


class TriageOut(BaseModel):
    component: str
    component_confidence: float
    severity: str
    duplicates: list[Duplicate]


class Triage:
    def __init__(self, records: list[Record], k: int = 3, threshold: float = 0.25) -> None:
        self.index = Index(make_embedder("tfidf")).build(records)
        self.models = {field: train(records, field) for field in ("component", "severity")}
        self.k, self.threshold = k, threshold

    def analyze(self, title: str, body: str = "") -> TriageOut:
        text = f"{title}. {clean_text(body)}"
        hits = [h for h in self.index.search(text, k=self.k) if h.score >= self.threshold]
        component_model = self.models["component"]
        probabilities = component_model.predict_proba([text])[0]
        return TriageOut(
            component=str(component_model.classes_[probabilities.argmax()]),
            component_confidence=round(float(probabilities.max()), 2),
            severity=str(self.models["severity"].predict([text])[0]),
            duplicates=[Duplicate(number=h.record.number, title=h.record.title, score=round(h.score, 2)) for h in hits],
        )


def create_app(triage: Triage | None = None) -> FastAPI:
    service = triage or Triage(load_records())
    app = FastAPI(title="Bug triage assistant")

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    @app.post("/triage", response_model=TriageOut)
    def triage_issue(issue: IssueIn) -> TriageOut:
        return service.analyze(issue.title, issue.body)

    return app
# --- triage/cli.py ---
"""Command line: python -m triage.cli "title" --body "details"."""
import argparse

from triage.clean import load_records
from triage.service import Triage


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Triage one bug report")
    parser.add_argument("title")
    parser.add_argument("--body", default="")
    parser.add_argument("--data", help="issues JSON saved by triage.fetch (default: sample)")
    args = parser.parse_args(argv)
    print(Triage(load_records(args.data)).analyze(args.title, args.body).model_dump_json(indent=1))


if __name__ == "__main__":
    main()
# --- tests/test_service.py ---
from fastapi.testclient import TestClient

from triage.clean import load_records
from triage.service import Triage, create_app

client = TestClient(create_app(Triage(load_records())))


def test_health():
    assert client.get("/health").json() == {"status": "ok"}


def test_finds_duplicate_and_component():
    reply = client.post("/triage", json={"title": "Google sign in redirect loop",
                                         "body": "OAuth keeps sending me back to the login page"})
    data = reply.json()
    assert reply.status_code == 200
    assert data["component"] == "auth"
    assert {d["number"] for d in data["duplicates"]} & {19, 25}


def test_unrelated_report_has_no_duplicates():
    data = client.post("/triage", json={"title": "Printer icon is blurry"}).json()
    assert data["duplicates"] == []


def test_missing_title_is_rejected():
    assert client.post("/triage", json={"body": "no title"}).status_code == 422
