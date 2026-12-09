import json
from typing import Literal
from pydantic import BaseModel, Field, ValidationError

class Triage(BaseModel):
    component: Literal["auth", "sync", "ui", "editor"]
    severity: Literal["S1", "S2", "S3", "S4"]
    steps: list[str] = Field(min_length=1)
    expected: str
    actual: str
    confidence: float = Field(ge=0, le=1)

def parse_triage(reply_texts):
    error_note = None
    for text in reply_texts:
        try:
            return Triage.model_validate_json(text)
        except ValidationError as error:
            error_note = "; ".join(f"{e['loc'][0]}: {e['msg']}" for e in error.errors())
    return f"needs human triage ({error_note})"

good = json.dumps({"component": "sync", "severity": "S2", "steps": ["Open laptop lid", "Wait 1 minute"],
                   "expected": "Sync resumes", "actual": "Sync stays paused", "confidence": 0.82})
bad = json.dumps({"component": "network", "severity": "high", "steps": [], "expected": "", "actual": "", "confidence": 1.4})
print(parse_triage([good]))
print(parse_triage([bad, bad]))