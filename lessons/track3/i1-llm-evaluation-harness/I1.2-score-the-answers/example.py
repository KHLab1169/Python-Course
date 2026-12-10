import json
from pydantic import BaseModel, Field, ValidationError

class Verdict(BaseModel):
    correctness: int = Field(ge=1, le=5)
    grounded: bool
    reason: str

def parse_verdict(text: str) -> Verdict:
    """Models often wrap JSON in prose or code fences: take the outermost braces."""
    start, end = text.find("{"), text.rfind("}")
    if start == -1 or end < start:
        raise ValueError("no JSON object found")
    return Verdict.model_validate(json.loads(text[start:end + 1]))

replies = [
    'Sure! Here is my grading:\n```json\n{"correctness": 4, "grounded": true, "reason": "Matches the policy."}\n```',
    '{"correctness": 9, "grounded": true, "reason": "Great"}',
    "I would rate this answer highly.",
]
for r in replies:
    try:
        print("ok    ", parse_verdict(r))
    except (ValueError, ValidationError) as exc:
        print("reject", type(exc).__name__, str(exc).splitlines()[0])