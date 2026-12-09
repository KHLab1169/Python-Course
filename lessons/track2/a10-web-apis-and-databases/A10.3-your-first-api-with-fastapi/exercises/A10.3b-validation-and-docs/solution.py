"""Validation rules and a custom error format.  Demo: python main.py"""
from datetime import date
from typing import Literal

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, field_validator


class TodoIn(BaseModel):
    title: str = Field(min_length=1, max_length=200, examples=["Buy milk"])
    priority: Literal["low", "normal", "high"] = "normal"
    estimate_minutes: int | None = Field(default=None, ge=1, le=600)
    due: date | None = None

    @field_validator("title")
    @classmethod
    def title_not_blank(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("title cannot be blank")
        return v


app = FastAPI(title="Todos", description="Todo API with strict validation")


@app.exception_handler(RequestValidationError)
async def validation_error(request: Request, exc: RequestValidationError) -> JSONResponse:
    details = [
        {"field": ".".join(str(p) for p in err["loc"][1:]) or "body", "message": err["msg"]}
        for err in exc.errors()
    ]
    return JSONResponse(status_code=422, content={"error": "validation_failed", "details": details})


@app.post("/todos", status_code=201, summary="Create a todo",
          responses={422: {"description": "The body failed validation"}})
def create_todo(todo: TodoIn) -> TodoIn:
    return todo


if __name__ == "__main__":
    from fastapi.testclient import TestClient

    c = TestClient(app)
    ok = c.post("/todos", json={"title": "  Buy milk ", "priority": "high", "due": "2026-11-02"})
    print(ok.status_code, ok.json())

    bad = c.post("/todos", json={"title": "   ", "priority": "urgent", "estimate_minutes": 0})
    print(bad.status_code)
    for d in bad.json()["details"]:
        print(f"  {d['field']}: {d['message']}")

    schema = c.get("/openapi.json").json()["components"]["schemas"]["TodoIn"]["properties"]
    assert schema["title"]["maxLength"] == 200
    assert schema["priority"]["enum"] == ["low", "normal", "high"]
    print("OpenAPI shows the constraints. Run `uvicorn main:app --reload` and open /docs to see them.")
