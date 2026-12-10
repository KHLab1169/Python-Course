import json
import re
from pydantic import BaseModel, Field, ValidationError

class Verdict(BaseModel):
    reasoning: str = Field(min_length=10)
    correctness: int = Field(ge=1, le=5)
    grounded: bool

def extract_json(text):
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if not match:
        raise ValueError("no JSON object in the reply")
    return json.loads(match.group(0))

def judge(reply_fn, max_attempts=2):
    feedback = ""
    for attempt in range(1, max_attempts + 1):
        raw = reply_fn(feedback)
        try:
            return Verdict.model_validate(extract_json(raw)), attempt
        except (ValueError, ValidationError) as error:
            feedback = f"Your previous reply was invalid: {str(error).splitlines()[0]}. Reply with JSON only."
    raise RuntimeError("judge never produced a valid verdict")

replies = iter([
    'Sure! Here is my verdict:\n```json\n{"reasoning": "States 30 days as in the policy.", "correctness": 9, "grounded": true}\n```',
    '{"reasoning": "States 30 days as in the policy.", "correctness": 5, "grounded": true}',
])
verdict, attempts = judge(lambda feedback: next(replies))
print(verdict, "| attempts:", attempts)