import json
from pydantic import BaseModel, Field, ValidationError

class WriteTest(BaseModel):
    path: str = Field(pattern=r"^tests/test_[a-z0-9_]+\.py$")
    content: str = Field(min_length=10, max_length=20_000)

class RunTests(BaseModel):
    pass

TOOLS = {"write_test": WriteTest, "run_tests": RunTests}

def schema_for_model():
    return [{"name": n, "input_schema": m.model_json_schema()} for n, m in TOOLS.items()]

def execute(call):
    model = TOOLS.get(call["name"])
    if model is None:
        return {"error": f"unknown tool {call['name']!r}"}
    try:
        args = model.model_validate(call["input"])
    except ValidationError as error:
        return {"error": error.errors()[0]["msg"]}
    return {"ok": f"{call['name']} accepted {args.model_dump() if call['name'] == 'run_tests' else args.path}"}

print(json.dumps(schema_for_model()[0]["input_schema"]["properties"]["path"]))
for call in [{"name": "write_test", "input": {"path": "tests/test_pricing.py", "content": "def test_x():\n    assert 1"}},
             {"name": "write_test", "input": {"path": "../../.bashrc", "content": "echo pwned >> ~/.bashrc"}},
             {"name": "delete_files", "input": {}}]:
    print(call["name"], "->", execute(call))