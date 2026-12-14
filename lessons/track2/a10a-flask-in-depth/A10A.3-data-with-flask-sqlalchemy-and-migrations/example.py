# pip install flask flask-sqlalchemy flask-migrate, then run: python try_it.py
# --- notes/__init__.py ---
from flask import Flask

from .config import Config
from .db import db, migrate


def create_app(config_class=Config):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(config_class)
    app.config.from_prefixed_env()
    db.init_app(app)
    migrate.init_app(app, db)

    from . import models  # noqa: F401  (registers the models with db)
    from .api import api
    from .pages import pages

    app.register_blueprint(pages)
    app.register_blueprint(api)
    return app
# --- notes/config.py ---
class Config:
    SECRET_KEY = "dev-only-change-me"
    SQLALCHEMY_DATABASE_URI = "sqlite:///notes.db"  # a file in the instance folder


class TestingConfig(Config):
    TESTING = True
    SECRET_KEY = "testing"
    SQLALCHEMY_DATABASE_URI = "sqlite://"  # in memory: gone when the app is
# --- notes/db.py ---
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


db = SQLAlchemy(model_class=Base)
migrate = Migrate()
# --- notes/models.py ---
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from .db import db


class Note(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    text: Mapped[str] = mapped_column(String(500))

    def to_dict(self):
        return {"id": self.id, "text": self.text}
# --- notes/pages.py ---
from flask import Blueprint, render_template_string
from sqlalchemy import select

from .db import db
from .models import Note

pages = Blueprint("pages", __name__)

PAGE = """<h1>Notes</h1>
<ul>{% for note in notes %}<li>{{ note.text }}</li>{% endfor %}</ul>"""


@pages.get("/")
def index():
    notes = db.session.scalars(select(Note).order_by(Note.id)).all()
    return render_template_string(PAGE, notes=notes)
# --- notes/api.py ---
from flask import Blueprint, request
from sqlalchemy import select

from .db import db
from .models import Note

api = Blueprint("api", __name__, url_prefix="/api")


@api.get("/notes")
def list_notes():
    notes = db.session.scalars(select(Note).order_by(Note.id)).all()
    return {"notes": [note.to_dict() for note in notes]}


@api.get("/notes/<int:note_id>")
def get_note(note_id):
    return db.get_or_404(Note, note_id).to_dict()


@api.post("/notes")
def add_note():
    text = (request.get_json(silent=True) or {}).get("text", "").strip()
    if not text or len(text) > 500:
        return {"error": "text must be 1 to 500 characters"}, 400
    note = Note(text=text)
    db.session.add(note)
    db.session.commit()
    return note.to_dict(), 201


@api.delete("/notes/<int:note_id>")
def delete_note(note_id):
    db.session.delete(db.get_or_404(Note, note_id))
    db.session.commit()
    return "", 204
# --- try_it.py ---
from notes import create_app
from notes.config import TestingConfig
from notes.db import db

app = create_app(TestingConfig)
with app.app_context():
    db.create_all()

client = app.test_client()
for text in ["Buy oolong", "Call the plumber", ""]:
    r = client.post("/api/notes", json={"text": text})
    print("POST", repr(text), r.status_code, r.get_json())

print("GET /api/notes/2:", client.get("/api/notes/2").get_json())
print("GET /api/notes/9:", client.get("/api/notes/9").status_code)
r = client.delete("/api/notes/1")
print("DELETE /api/notes/1:", r.status_code, repr(r.text))
print("GET /api/notes:", client.get("/api/notes").get_json())
