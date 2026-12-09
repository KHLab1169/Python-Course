# --- test_shelf.py ---
"""Run:
    pytest -q --cov=shelf_app --cov-report=term-missing --cov-fail-under=90
    mypy --strict shelf_app.py test_shelf.py
"""
from collections.abc import Iterator
from datetime import date

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from shelf_app import (
    ALLOWED, Base, Book, InvalidTransition, Status, app, compute_stats, get_db, next_status,
)


@pytest.fixture
def client() -> Iterator[TestClient]:
    engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
    Base.metadata.create_all(engine)
    TestSession = sessionmaker(engine, expire_on_commit=False)

    def override() -> Iterator[Session]:
        with TestSession() as db:
            yield db

    app.dependency_overrides[get_db] = override
    yield TestClient(app)
    app.dependency_overrides.clear()


def add(client: TestClient, title: str = "Nikolski") -> int:
    r = client.post("/books", json={"title": title, "author": "Nicolas Dickner"})
    assert r.status_code == 201
    book_id: int = r.json()["id"]
    return book_id


def move(client: TestClient, book_id: int, *statuses: str) -> int:
    code = 0
    for s in statuses:
        code = client.patch(f"/books/{book_id}/status", json={"status": s, "on": "2026-10-01"}).status_code
    return code


# ---- unit tests: the rules, no HTTP ----
@pytest.mark.parametrize("current,new", [(c, n) for c in Status for n in ALLOWED[c]])
def test_allowed_transitions(current: Status, new: Status) -> None:
    assert next_status(current, new) is new


@pytest.mark.parametrize("current,new", [
    (Status.WANT, Status.FINISHED), (Status.FINISHED, Status.READING), (Status.READING, Status.WANT),
])
def test_forbidden_transitions(current: Status, new: Status) -> None:
    with pytest.raises(InvalidTransition):
        next_status(current, new)


def test_compute_stats_empty_and_mixed() -> None:
    assert compute_stats([]).average_rating is None
    books = [
        Book(title="a", author="x", status=Status.FINISHED, rating=4, finished_on=date(2026, 9, 3)),
        Book(title="b", author="x", status=Status.FINISHED, rating=5, finished_on=date(2026, 10, 1)),
        Book(title="c", author="x", status=Status.READING),
    ]
    s = compute_stats(books)
    assert s.by_status == {"want": 0, "reading": 1, "finished": 2, "abandoned": 0}
    assert s.finished_per_month == {"2026-09": 1, "2026-10": 1}
    assert s.average_rating == 4.5


# ---- API tests: behaviour through HTTP ----
def test_full_reading_flow(client: TestClient) -> None:
    book_id = add(client)
    assert move(client, book_id, "reading", "finished") == 200
    r = client.put(f"/books/{book_id}/rating", json={"rating": 5})
    assert r.json()["rating"] == 5 and r.json()["finished_on"] == "2026-10-01"


def test_cannot_skip_reading(client: TestClient) -> None:
    assert move(client, add(client), "finished") == 409


def test_cannot_rate_unfinished(client: TestClient) -> None:
    assert client.put(f"/books/{add(client)}/rating", json={"rating": 3}).status_code == 409


@pytest.mark.parametrize("rating", [0, 6, "five"])
def test_rating_out_of_range(client: TestClient, rating: object) -> None:
    book_id = add(client)
    move(client, book_id, "reading", "finished")
    assert client.put(f"/books/{book_id}/rating", json={"rating": rating}).status_code == 422


def test_filter_by_status_and_404(client: TestClient) -> None:
    a, _ = add(client, "A"), add(client, "B")
    move(client, a, "reading")
    assert [b["title"] for b in client.get("/books", params={"status": "reading"}).json()] == ["A"]
    assert client.patch("/books/999/status", json={"status": "reading"}).status_code == 404


def test_stats_endpoint(client: TestClient) -> None:
    book_id = add(client)
    move(client, book_id, "reading", "finished")
    client.put(f"/books/{book_id}/rating", json={"rating": 4})
    assert client.get("/stats").json()["average_rating"] == 4.0
