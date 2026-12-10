# --- test_notes_api.py ---
"""Run with:  pytest -q
Each test gets a brand-new in-memory database through a dependency override."""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

import notes  # noqa: F401  registers the Note model and the /notes routes
from app import Base, app, get_db


@pytest.fixture
def client():
    engine = create_engine("sqlite://", connect_args={"check_same_thread": False},
                           poolclass=StaticPool)
    Base.metadata.create_all(engine)
    TestSession = sessionmaker(engine, expire_on_commit=False)

    def override_get_db():
        with TestSession() as db:
            yield db

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()
    engine.dispose()


def auth(client, name="ada", password="a long password"):
    creds = {"username": name, "password": password}
    assert client.post("/auth/register", json=creds).status_code == 201
    token = client.post("/auth/login", json=creds).json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_notes_require_a_token(client):
    assert client.get("/notes").status_code == 401
    assert client.get("/notes", headers={"Authorization": "Bearer nope"}).status_code == 401


def test_create_read_update_delete(client):
    h = auth(client)
    note = client.post("/notes", json={"title": "First", "body": "hello"}, headers=h).json()
    assert client.get(f"/notes/{note['id']}", headers=h).json()["body"] == "hello"
    r = client.put(f"/notes/{note['id']}", json={"title": "Renamed", "body": ""}, headers=h)
    assert r.json()["title"] == "Renamed"
    assert client.delete(f"/notes/{note['id']}", headers=h).status_code == 204
    assert client.get(f"/notes/{note['id']}", headers=h).status_code == 404


def test_users_cannot_see_each_others_notes(client):
    ada, bob = auth(client, "ada"), auth(client, "bob")
    secret = client.post("/notes", json={"title": "Bob only"}, headers=bob).json()
    assert client.get(f"/notes/{secret['id']}", headers=ada).status_code == 404
    assert client.delete(f"/notes/{secret['id']}", headers=ada).status_code == 404
    assert client.get("/notes", headers=ada).json()["total"] == 0


@pytest.mark.parametrize("limit,offset,expected", [(10, 0, 10), (10, 20, 5), (100, 0, 25), (10, 30, 0)])
def test_pagination(client, limit, offset, expected):
    h = auth(client)
    for i in range(25):
        client.post("/notes", json={"title": f"n{i}"}, headers=h)
    page = client.get("/notes", params={"limit": limit, "offset": offset}, headers=h).json()
    assert page["total"] == 25
    assert len(page["items"]) == expected


def test_search_matches_title_and_body_case_insensitively(client):
    h = auth(client)
    client.post("/notes", json={"title": "Shopping", "body": "eggs"}, headers=h)
    client.post("/notes", json={"title": "Work", "body": "buy EGGS for the office"}, headers=h)
    client.post("/notes", json={"title": "Ideas", "body": "100% done"}, headers=h)
    assert client.get("/notes", params={"q": "eggs"}, headers=h).json()["total"] == 2
    assert client.get("/notes", params={"q": "%"}, headers=h).json()["total"] == 1  # literal %


@pytest.mark.parametrize("payload", [{}, {"title": ""}, {"title": "x" * 201}])
def test_invalid_notes_are_rejected(client, payload):
    assert client.post("/notes", json=payload, headers=auth(client)).status_code == 422


def test_duplicate_username_and_bad_password(client):
    auth(client, "ada")
    assert client.post("/auth/register", json={"username": "ada", "password": "another one"}).status_code == 409
    assert client.post("/auth/login", json={"username": "ada", "password": "wrong password"}).status_code == 401


def test_openapi_describes_the_api(client):
    spec = client.get("/openapi.json").json()
    assert {"/auth/register", "/auth/login", "/notes", "/notes/{note_id}"} <= set(spec["paths"])
    assert "HTTPBearer" in spec["components"]["securitySchemes"]

# --- requirements.txt ---
fastapi
uvicorn[standard]
sqlalchemy>=2.0
pydantic>=2

# --- Dockerfile ---
# Build:  docker build -t notes-api .
# Run:    docker run --rm -p 8000:8000 -v notes-data:/data notes-api
# Then open http://localhost:8000/docs and read through every endpoint.
FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 \
    DATABASE_URL=sqlite:////data/notes.db
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py notes.py ./
RUN useradd --create-home appuser && mkdir /data && chown appuser /data
USER appuser
EXPOSE 8000
CMD ["uvicorn", "notes:app", "--host", "0.0.0.0", "--port", "8000"]
