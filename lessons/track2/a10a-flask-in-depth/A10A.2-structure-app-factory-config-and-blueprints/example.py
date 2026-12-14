# pip install flask, then run: python try_it.py (or: flask --app notes run --debug)
# --- notes/__init__.py ---
from flask import Flask

from .config import Config


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    app.config.from_prefixed_env()  # FLASK_SECRET_KEY=... and friends override the class
    app.extensions["notes"] = []  # this app's own notes; the next lesson moves them to a database

    from .api import api
    from .pages import pages

    app.register_blueprint(pages)
    app.register_blueprint(api)
    return app
# --- notes/config.py ---
class Config:
    SECRET_KEY = "dev-only-change-me"  # production sets FLASK_SECRET_KEY instead
    NOTES_PER_PAGE = 20


class TestingConfig(Config):
    TESTING = True
    SECRET_KEY = "testing"
# --- notes/pages.py ---
from flask import Blueprint, current_app, render_template_string

pages = Blueprint("pages", __name__)

PAGE = """<h1>Notes</h1>
<ul>{% for note in notes %}<li>{{ note }}</li>{% endfor %}</ul>
<p><a href="{{ url_for('api.list_notes') }}">as JSON</a></p>"""


@pages.get("/")
def index():
    notes = current_app.extensions["notes"][: current_app.config["NOTES_PER_PAGE"]]
    return render_template_string(PAGE, notes=notes)
# --- notes/api.py ---
from flask import Blueprint, current_app, request

api = Blueprint("api", __name__, url_prefix="/api")


@api.get("/notes")
def list_notes():
    return {"notes": current_app.extensions["notes"]}


@api.post("/notes")
def add_note():
    text = (request.get_json(silent=True) or {}).get("text", "").strip()
    if not text:
        return {"error": "text is required"}, 400
    current_app.extensions["notes"].append(text)
    return {"text": text}, 201
# --- try_it.py ---
import os

from notes import create_app
from notes.config import TestingConfig

first = create_app(TestingConfig)
second = create_app(TestingConfig)
print("Routes:", sorted(f"{r.rule} -> {r.endpoint}" for r in first.url_map.iter_rules()))

print(first.test_client().post("/api/notes", json={"text": "Buy oolong"}).status_code)
print("first:", first.test_client().get("/api/notes").get_json())
print("second:", second.test_client().get("/api/notes").get_json())
print("empty text:", first.test_client().post("/api/notes", json={"text": " "}).get_json())

os.environ["FLASK_NOTES_PER_PAGE"] = "50"
print("NOTES_PER_PAGE:", repr(create_app().config["NOTES_PER_PAGE"]))
