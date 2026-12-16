# --- bookmarks/__init__.py ---
from flask import Flask

from .config import Config


SHARED = []


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    app.config.from_prefixed_env()
    app.extensions["bookmarks"] = SHARED

    from .api import api
    from .pages import pages

    app.register_blueprint(pages)
    app.register_blueprint(api)
    return app
# --- bookmarks/config.py ---
class Config:
    SECRET_KEY = "dev-only-change-me"


class TestingConfig(Config):
    TESTING = True
    SECRET_KEY = "testing"
# --- bookmarks/rules.py ---
def valid(title, url):
    return bool(title) and url.startswith(("http://", "https://"))
# --- bookmarks/pages.py ---
from flask import Blueprint, current_app, redirect, render_template_string, request, url_for

from .rules import valid

pages = Blueprint("pages", __name__)

PAGE = """<h1>Bookmarks</h1>
<form method="post" action="{{ url_for('pages.add') }}">
  <input name="title"> <input name="url"> <button>Add</button>
</form>
<ul>{% for b in bookmarks %}<li><a href="{{ b.url }}">{{ b.title }}</a></li>{% endfor %}</ul>"""


@pages.get("/")
def index():
    return render_template_string(PAGE, bookmarks=current_app.extensions["bookmarks"])


@pages.post("/add")
def add():
    title, url = request.form.get("title", "").strip(), request.form.get("url", "").strip()
    if not valid(title, url):
        return "A title and an http(s) address are required.", 400
    current_app.extensions["bookmarks"].append({"title": title, "url": url})
    return redirect(url_for(".index"))
# --- bookmarks/api.py ---
from flask import Blueprint, current_app

api = Blueprint("api", __name__, url_prefix="/api")


@api.get("/bookmarks")
def list_bookmarks():
    return {"bookmarks": current_app.extensions["bookmarks"]}
# --- test_bookmarks.py ---
import pytest

from bookmarks import create_app
from bookmarks.config import TestingConfig

FLASK = {"title": "Flask", "url": "https://flask.palletsprojects.com"}


@pytest.fixture
def app():
    return create_app(TestingConfig)


@pytest.fixture
def client(app):
    return app.test_client()


def test_adding_a_bookmark_redirects_and_lists_it(client):
    r = client.post("/add", data=FLASK)
    assert r.status_code == 302
    assert r.headers["Location"] == "/"
    assert '<a href="https://flask.palletsprojects.com">Flask</a>' in client.get("/").text


@pytest.mark.parametrize("url", ["javascript:alert(1)", "flask.palletsprojects.com", ""])
def test_a_bad_address_is_refused(client, url):
    assert client.post("/add", data={"title": "Bad", "url": url}).status_code == 400
    assert client.get("/api/bookmarks").get_json() == {"bookmarks": []}


def test_json_list(client):
    client.post("/add", data=FLASK)
    assert client.get("/api/bookmarks").get_json() == {"bookmarks": [FLASK]}


def test_two_apps_do_not_share_bookmarks(client):
    client.post("/add", data=FLASK)
    other = create_app(TestingConfig).test_client()
    assert other.get("/api/bookmarks").get_json() == {"bookmarks": []}


def test_secret_key_comes_from_the_environment(monkeypatch):
    monkeypatch.setenv("FLASK_SECRET_KEY", "from-the-environment")
    assert create_app().config["SECRET_KEY"] == "from-the-environment"
