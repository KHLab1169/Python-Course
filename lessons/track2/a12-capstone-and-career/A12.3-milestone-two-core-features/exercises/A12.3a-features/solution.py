"""Shelf core features, built as vertical slices on the walking skeleton.

Slice checklist (each slice = model + rule + endpoint + test, merged on its own):
  [x] 1. Add and list books, filter by status
  [x] 2. Move a book through its reading status: want -> reading -> finished (or abandoned)
  [x] 3. Rate a finished book from 1 to 5
  [x] 4. Reading stats: counts per status, books finished per month, average rating
Out of scope for v1: users, search, imports.
"""
import enum
from collections import Counter
from collections.abc import Iterator
from datetime import date

from fastapi import Depends, FastAPI, HTTPException, Query
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import String, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, sessionmaker
from sqlalchemy.pool import StaticPool

engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
SessionLocal = sessionmaker(engine, expire_on_commit=False)


class Base(DeclarativeBase):
    pass


class Status(str, enum.Enum):
    WANT = "want"
    READING = "reading"
    FINISHED = "finished"
    ABANDONED = "abandoned"


# the rule lives in data, so it is easy to read and to test
ALLOWED: dict[Status, set[Status]] = {
    Status.WANT: {Status.READING},
    Status.READING: {Status.FINISHED, Status.ABANDONED},
    Status.ABANDONED: {Status.READING},
    Status.FINISHED: set(),
}


class InvalidTransition(Exception):
    pass


def next_status(current: Status, new: Status) -> Status:
    if new not in ALLOWED[current]:
        raise InvalidTransition(f"cannot go from {current.value} to {new.value}")
    return new


class Book(Base):
    __tablename__ = "books"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(300))
    author: Mapped[str] = mapped_column(String(200))
    status: Mapped[Status] = mapped_column(default=Status.WANT)
    rating: Mapped[int | None] = mapped_column(default=None)
    finished_on: Mapped[date | None] = mapped_column(default=None)


class BookIn(BaseModel):
    title: str = Field(min_length=1, max_length=300)
    author: str = Field(min_length=1, max_length=200)


class BookOut(BookIn):
    model_config = ConfigDict(from_attributes=True)
    id: int
    status: Status
    rating: int | None
    finished_on: date | None


class StatusChange(BaseModel):
    status: Status
    on: date | None = None  # defaults to today when finishing


class RatingIn(BaseModel):
    rating: int = Field(ge=1, le=5)


class Stats(BaseModel):
    by_status: dict[str, int]
    finished_per_month: dict[str, int]
    average_rating: float | None


def get_db() -> Iterator[Session]:
    with SessionLocal() as db:
        yield db


def get_book(db: Session, book_id: int) -> Book:
    book = db.get(Book, book_id)
    if book is None:
        raise HTTPException(404, "Book not found")
    return book


app = FastAPI(title="Shelf")
Base.metadata.create_all(engine)


@app.post("/books", response_model=BookOut, status_code=201)
def add_book(data: BookIn, db: Session = Depends(get_db)) -> Book:
    book = Book(**data.model_dump())
    db.add(book)
    db.commit()
    return book


@app.get("/books", response_model=list[BookOut])
def list_books(status: Status | None = Query(default=None),
               db: Session = Depends(get_db)) -> list[Book]:
    stmt = select(Book).order_by(Book.id)
    if status is not None:
        stmt = stmt.where(Book.status == status)
    return list(db.scalars(stmt))


@app.patch("/books/{book_id}/status", response_model=BookOut)
def change_status(book_id: int, change: StatusChange, db: Session = Depends(get_db)) -> Book:
    book = get_book(db, book_id)
    try:
        book.status = next_status(book.status, change.status)
    except InvalidTransition as e:
        raise HTTPException(409, str(e)) from None
    if book.status is Status.FINISHED:
        book.finished_on = change.on or date.today()
    db.commit()
    return book


@app.put("/books/{book_id}/rating", response_model=BookOut)
def rate(book_id: int, data: RatingIn, db: Session = Depends(get_db)) -> Book:
    book = get_book(db, book_id)
    if book.status is not Status.FINISHED:
        raise HTTPException(409, "Only finished books can be rated")
    book.rating = data.rating
    db.commit()
    return book


def compute_stats(books: list[Book]) -> Stats:
    """Pure function: easy to unit-test without HTTP."""
    by_status = Counter(b.status.value for b in books)
    months = Counter(b.finished_on.strftime("%Y-%m") for b in books if b.finished_on)
    ratings = [b.rating for b in books if b.rating is not None]
    return Stats(
        by_status={s.value: by_status.get(s.value, 0) for s in Status},
        finished_per_month=dict(sorted(months.items())),
        average_rating=round(sum(ratings) / len(ratings), 2) if ratings else None,
    )


@app.get("/stats", response_model=Stats)
def stats(db: Session = Depends(get_db)) -> Stats:
    return compute_stats(list(db.scalars(select(Book))))


if __name__ == "__main__":  # pragma: no cover  (demo only)
    from fastapi.testclient import TestClient

    c = TestClient(app)
    ids = [c.post("/books", json={"title": t, "author": a}).json()["id"] for t, a in [
        ("Kamouraska", "Anne Hébert"), ("The Dispossessed", "Ursula K. Le Guin"), ("Nikolski", "Nicolas Dickner")]]
    c.patch(f"/books/{ids[0]}/status", json={"status": "reading"})
    c.patch(f"/books/{ids[0]}/status", json={"status": "finished", "on": "2026-10-12"})
    c.put(f"/books/{ids[0]}/rating", json={"rating": 5})
    c.patch(f"/books/{ids[1]}/status", json={"status": "reading"})
    print(c.patch(f"/books/{ids[2]}/status", json={"status": "finished"}).json())
    print(c.put(f"/books/{ids[1]}/rating", json={"rating": 4}).json())
    print(c.get("/stats").json())
    print([b["title"] for b in c.get("/books", params={"status": "reading"}).json()])
