from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field

class Report(BaseModel):
    title: str = Field(min_length=3)
    body: str = ""

class Candidate(BaseModel):
    id: int
    score: float

class TriageResult(BaseModel):
    duplicates: list[Candidate]
    component: str
    confidence: float

class RealIndex:
    def search(self, text, k):
        raise RuntimeError("loads the full index from disk")

class RealLabeller:
    def label(self, text):
        raise RuntimeError("calls the paid model API")

def get_index():
    return RealIndex()

def get_labeller():
    return RealLabeller()

app = FastAPI(title="Bug triage assistant")

@app.post("/triage", response_model=TriageResult)
def triage(report: Report, index=Depends(get_index), labeller=Depends(get_labeller)):
    text = f"{report.title}. {report.body}"
    component, confidence = labeller.label(text)
    return TriageResult(duplicates=[Candidate(id=i, score=s) for i, s in index.search(text, 3)],
                        component=component, confidence=confidence)

class FakeIndex:
    def search(self, text, k):
        return [(101, 0.82), (170, 0.41), (118, 0.05)][:k]

class FakeLabeller:
    def label(self, text):
        return ("editor", 0.9) if "save" in text.lower() else ("unknown", 0.2)

app.dependency_overrides[get_index] = FakeIndex
app.dependency_overrides[get_labeller] = FakeLabeller
client = TestClient(app)
r = client.post("/triage", json={"title": "Crash on save", "body": "Large files only"})
print(r.status_code, r.json())
print(client.post("/triage", json={"title": "x"}).status_code, "- title too short")