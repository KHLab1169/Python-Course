# Uses notes/ from lesson A10A.3. Replace models.py and api.py with these;
# then: flask --app notes db migrate -m "add pinned", read the script, flask --app notes db upgrade.
# --- notes/models.py ---
from sqlalchemy import String, false
from sqlalchemy.orm import Mapped, mapped_column

from .db import db


class Note(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    text: Mapped[str] = mapped_column(String(500))
    pinned: Mapped[bool] = mapped_column(default=False, server_default=false())

    def to_dict(self):
        return {"id": self.id, "text": self.text, "pinned": self.pinned}
# --- notes/api.py ---
from flask import Blueprint, request
from sqlalchemy import select

from .db import db
from .models import Note

api = Blueprint("api", __name__, url_prefix="/api")


@api.get("/notes")
def list_notes():
    query = select(Note).order_by(Note.pinned.desc(), Note.id.desc())
    return {"notes": [note.to_dict() for note in db.session.scalars(query)]}


@api.get("/notes/<int:note_id>")
def get_note(note_id):
    return db.get_or_404(Note, note_id).to_dict()


@api.post("/notes")
def add_note():
    data = request.get_json(silent=True) or {}
    text = str(data.get("text", "")).strip()
    pinned = data.get("pinned", False)
    if not text or len(text) > 500:
        return {"error": "text must be 1 to 500 characters"}, 400
    if not isinstance(pinned, bool):
        return {"error": "pinned must be true or false"}, 400
    note = Note(text=text, pinned=pinned)
    db.session.add(note)
    db.session.commit()
    return note.to_dict(), 201


@api.patch("/notes/<int:note_id>")
def pin_note(note_id):
    note = db.get_or_404(Note, note_id)
    pinned = (request.get_json(silent=True) or {}).get("pinned")
    if not isinstance(pinned, bool):
        return {"error": "pinned must be true or false"}, 400
    note.pinned = pinned
    db.session.commit()
    return note.to_dict()


@api.delete("/notes/<int:note_id>")
def delete_note(note_id):
    db.session.delete(db.get_or_404(Note, note_id))
    db.session.commit()
    return "", 204
# --- test_notes.py ---
import pytest

from notes import create_app
from notes.config import TestingConfig
from notes.db import db


@pytest.fixture
def client():
    app = create_app(TestingConfig)
    with app.app_context():
        db.create_all()
    return app.test_client()


def add(client, text, **extra):
    return client.post("/api/notes", json={"text": text, **extra})


def texts(client):
    return [(n["text"], n["pinned"]) for n in client.get("/api/notes").get_json()["notes"]]


def test_new_notes_are_not_pinned(client):
    assert add(client, "Buy oolong").get_json() == {"id": 1, "text": "Buy oolong", "pinned": False}


def test_a_note_can_be_created_pinned(client):
    assert add(client, "Rent", pinned=True).get_json()["pinned"] is True


@pytest.mark.parametrize("value", [1, "true", None, "false"])
def test_pinned_must_be_a_boolean_on_create(client, value):
    assert add(client, "x", pinned=value).status_code == 400


def test_patch_pins_and_unpins(client):
    add(client, "Buy oolong")
    assert client.patch("/api/notes/1", json={"pinned": True}).get_json()["pinned"] is True
    assert client.patch("/api/notes/1", json={"pinned": False}).get_json()["pinned"] is False


@pytest.mark.parametrize("body", [{}, {"pinned": "yes"}, {"pinned": 0}])
def test_patch_needs_a_boolean(client, body):
    add(client, "Buy oolong")
    assert client.patch("/api/notes/1", json=body).status_code == 400


def test_patch_on_a_missing_note_is_404(client):
    assert client.patch("/api/notes/9", json={"pinned": True}).status_code == 404


def test_pinned_first_then_newest_first(client):
    add(client, "old")
    add(client, "pinned old", pinned=True)
    add(client, "new")
    add(client, "pinned new", pinned=True)
    assert texts(client) == [("pinned new", True), ("pinned old", True), ("new", False), ("old", False)]
