from typing import Literal
from pydantic import BaseModel, Field, ValidationError

class Labels(BaseModel):
    component: Literal["auth", "sync", "ui", "api"]
    severity: Literal["critical", "major", "minor"]
    confidence: float = Field(ge=0, le=1)

good = '{"component": "auth", "severity": "critical", "confidence": 0.9}'
bad = '{"component": "login", "severity": "high", "confidence": 1.4}'

print(Labels.model_validate_json(good))
try:
    Labels.model_validate_json(bad)
except ValidationError as err:
    print(f"{err.error_count()} problems:")
    for problem in err.errors():
        print(" -", problem["loc"][0], "->", problem["msg"])
