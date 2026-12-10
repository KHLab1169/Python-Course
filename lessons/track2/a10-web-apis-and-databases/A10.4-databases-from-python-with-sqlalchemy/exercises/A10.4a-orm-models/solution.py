"""Todo API backed by SQLAlchemy.  Demo: python main.py"""
import os

from fastapi import Depends, FastAPI, HTTPException, status
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import String, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, sessionmaker
from sqlalchemy.pool import StaticPool

DATABASE_URL = os.environ.get("DATABASE_URL", "sqlite://")
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},  # FastAPI may use a session from another thread
    poolclass=StaticPool if DATABASE_URL == "sqlite://" else None,
)
SessionLocal = sessionmaker(engine, expire_on_commit=False)


class Base(DeclarativeBase):
    pass


class Todo(Base):
    __tablename__ = "todos"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200))
    done: Mapped[bool] = mapped_column(default=False)


class TodoIn(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    done: bool = False


class TodoOut(TodoIn):
    model_config = ConfigDict(from_attributes=True)
    id: int


def get_db():
    with SessionLocal() as db:
        yield db


app = FastAPI(title="Todos")
Base.metadata.create_all(engine)


def get_or_404(db: Session, todo_id: int) -> Todo:
    todo = db.get(Todo, todo_id)
    if todo is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, f"Todo {todo_id} not found")
    return todo


@app.post("/todos", response_model=TodoOut, status_code=201)
def create_todo(data: TodoIn, db: Session = Depends(get_db)):
    todo = Todo(**data.model_dump())
    db.add(todo)
    db.commit()
    return todo


@app.get("/todos", response_model=list[TodoOut])
def list_todos(db: Session = Depends(get_db)):
    return db.scalars(select(Todo).order_by(Todo.id)).all()


@app.get("/todos/{todo_id}", response_model=TodoOut)
def read_todo(todo_id: int, db: Session = Depends(get_db)):
    return get_or_404(db, todo_id)


@app.put("/todos/{todo_id}", response_model=TodoOut)
def replace_todo(todo_id: int, data: TodoIn, db: Session = Depends(get_db)):
    todo = get_or_404(db, todo_id)
    for field, value in data.model_dump().items():
        setattr(todo, field, value)
    db.commit()
    return todo


@app.delete("/todos/{todo_id}", status_code=204)
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    db.delete(get_or_404(db, todo_id))
    db.commit()


if __name__ == "__main__":
    from fastapi.testclient import TestClient

    c = TestClient(app)
    c.post("/todos", json={"title": "Model the data"})
    c.post("/todos", json={"title": "Write the endpoints"})
    c.put("/todos/1", json={"title": "Model the data", "done": True})
    assert c.delete("/todos/2").status_code == 204
    assert c.get("/todos/2").status_code == 404
    print(c.get("/todos").json())
    with SessionLocal() as db:  # the data really is in the database
        print("rows in table:", len(db.scalars(select(Todo)).all()))
