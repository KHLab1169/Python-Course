"""Todo CRUD with FastAPI.  Demo: python main.py   Server: uvicorn main:app --reload"""
from fastapi import FastAPI, HTTPException, Response, status
from pydantic import BaseModel, Field


class TodoIn(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    done: bool = False


class Todo(TodoIn):
    id: int


app = FastAPI(title="Todos")
todos: dict[int, Todo] = {}
next_id = 1


def get_or_404(todo_id: int) -> Todo:
    try:
        return todos[todo_id]
    except KeyError:
        raise HTTPException(status.HTTP_404_NOT_FOUND, f"Todo {todo_id} not found") from None


@app.post("/todos", response_model=Todo, status_code=status.HTTP_201_CREATED)
def create_todo(data: TodoIn) -> Todo:
    global next_id
    todo = Todo(id=next_id, **data.model_dump())
    todos[todo.id] = todo
    next_id += 1
    return todo


@app.get("/todos", response_model=list[Todo])
def list_todos(done: bool | None = None) -> list[Todo]:
    return [t for t in todos.values() if done is None or t.done == done]


@app.get("/todos/{todo_id}", response_model=Todo)
def read_todo(todo_id: int) -> Todo:
    return get_or_404(todo_id)


@app.put("/todos/{todo_id}", response_model=Todo)
def replace_todo(todo_id: int, data: TodoIn) -> Todo:
    get_or_404(todo_id)
    todos[todo_id] = Todo(id=todo_id, **data.model_dump())
    return todos[todo_id]


@app.delete("/todos/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(todo_id: int) -> Response:
    get_or_404(todo_id)
    del todos[todo_id]
    return Response(status_code=status.HTTP_204_NO_CONTENT)


if __name__ == "__main__":
    from fastapi.testclient import TestClient

    c = TestClient(app)
    r = c.post("/todos", json={"title": "Write tests"})
    assert r.status_code == 201 and r.json() == {"id": 1, "title": "Write tests", "done": False}
    c.post("/todos", json={"title": "Ship it", "done": True})
    assert len(c.get("/todos").json()) == 2
    assert [t["title"] for t in c.get("/todos", params={"done": True}).json()] == ["Ship it"]
    assert c.put("/todos/1", json={"title": "Write tests", "done": True}).json()["done"] is True
    assert c.delete("/todos/1").status_code == 204
    assert c.get("/todos/1").status_code == 404
    assert c.post("/todos", json={"title": ""}).status_code == 422
    print(c.get("/todos").json())
    print("CRUD checks passed")
