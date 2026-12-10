# --- pyproject.toml ---
[project]
name = "shelf"
version = "0.1.0"
description = "A reading-list API"
requires-python = ">=3.11"
dependencies = ["fastapi>=0.110", "sqlalchemy>=2.0", "uvicorn[standard]"]

[project.optional-dependencies]
dev = ["pytest", "httpx", "ruff", "mypy"]

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.pytest.ini_options]
pythonpath = ["src"]

# --- src/shelf/__init__.py ---
# --- src/shelf/db.py ---
import os
from collections.abc import Iterator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker
from sqlalchemy.pool import StaticPool

DATABASE_URL = os.environ.get("SHELF_DATABASE_URL", "sqlite://")
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool if DATABASE_URL == "sqlite://" else None,
)
SessionLocal = sessionmaker(engine, expire_on_commit=False)


class Base(DeclarativeBase):
    pass


def get_db() -> Iterator[Session]:
    with SessionLocal() as db:
        yield db

# --- src/shelf/main.py ---
"""Walking skeleton: one resource, stored in a real database, end to end."""

from fastapi import Depends, FastAPI
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import String, select
from sqlalchemy.orm import Mapped, Session, mapped_column

from shelf.db import Base, engine, get_db


class Book(Base):
    __tablename__ = "books"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(300))
    author: Mapped[str] = mapped_column(String(200))


class BookIn(BaseModel):
    title: str = Field(min_length=1, max_length=300)
    author: str = Field(min_length=1, max_length=200)


class BookOut(BookIn):
    model_config = ConfigDict(from_attributes=True)
    id: int


app = FastAPI(title="Shelf")
Base.metadata.create_all(engine)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/books", response_model=BookOut, status_code=201)
def add_book(data: BookIn, db: Session = Depends(get_db)) -> Book:
    book = Book(**data.model_dump())
    db.add(book)
    db.commit()
    return book


@app.get("/books", response_model=list[BookOut])
def list_books(db: Session = Depends(get_db)) -> list[Book]:
    return list(db.scalars(select(Book).order_by(Book.id)))

# --- tests/test_skeleton.py ---
from fastapi.testclient import TestClient

from shelf.main import app

client = TestClient(app)


def test_health() -> None:
    assert client.get("/health").json() == {"status": "ok"}


def test_add_then_list_round_trip() -> None:
    r = client.post("/books", json={"title": "Kamouraska", "author": "Anne Hébert"})
    assert r.status_code == 201
    assert {"title": "Kamouraska", "author": "Anne Hébert"}.items() <= r.json().items()
    assert r.json() in client.get("/books").json()

# --- NEXT-STEPS.md ---
Skeleton checklist
- [x] repo with README, .gitignore, LICENSE, pyproject.toml
- [x] one endpoint that writes to the database and one that reads it back
- [x] one test through the HTTP layer (pytest)
- [ ] CI runs ruff, mypy and pytest on every push (12.2b)
- [ ] deployed: Dockerfile from 10.5b, a free host, /health returns ok
- [ ] README says how to run it: pip install -e ".[dev]" then uvicorn shelf.main:app --reload
