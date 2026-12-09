from pydantic import BaseModel, Field, ValidationError

class Case(BaseModel):
    id: str
    question: str = Field(min_length=5)
    must_include: list[str] = []
    must_not_include: list[str] = []
    tags: list[str] = []

JSONL = """{"id": "ret-1", "question": "How long do I have to return an item?", "must_include": ["30 days"], "tags": ["returns"]}
{"id": "ret-2", "question": "Can I return a used mattress?", "must_include": ["no"], "must_not_include": ["30 days"], "tags": ["returns", "edge"]}
{"id": "oos-1", "question": "What's the weather tomorrow?", "must_include": ["can't help"], "tags": ["out-of-scope"]}
{"id": "bad-1", "question": "Hi", "tags": []}"""

cases, problems = [], []
for lineno, line in enumerate(JSONL.splitlines(), 1):
    try:
        cases.append(Case.model_validate_json(line))
    except ValidationError as error:
        problems.append(f"line {lineno}: {error.errors()[0]['loc'][0]} - {error.errors()[0]['msg']}")

print(len(cases), "cases loaded;", problems)
from collections import Counter
print("coverage by tag:", dict(Counter(t for c in cases for t in c.tags)))