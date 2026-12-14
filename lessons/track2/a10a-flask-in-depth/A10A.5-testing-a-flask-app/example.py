# Uses notes/ from lesson A10A.4.
# pip install flask flask-sqlalchemy flask-login flask-wtf pytest, then run: pytest -v
# --- conftest.py ---
import pytest

from notes import create_app
from notes.config import TestingConfig
from notes.extensions import db
from notes.models import User

PASSWORD = "a long enough password"


@pytest.fixture
def app():
    app = create_app(TestingConfig)
    with app.app_context():
        db.create_all()
    return app


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def login(app):
    """login("ada") creates ada and returns a client logged in as her."""

    def log_in_as(username):
        with app.app_context():
            user = User(username=username)
            user.set_password(PASSWORD)
            db.session.add(user)
            db.session.commit()
        client = app.test_client()
        r = client.post("/login", data={"username": username, "password": PASSWORD})
        assert r.status_code == 302, "login failed"
        return client

    return log_in_as
# --- test_notes.py ---
import pytest

from notes.extensions import db
from notes.models import Note

PRIVATE = [("GET", "/"), ("POST", "/notes"), ("POST", "/notes/1/edit"), ("POST", "/logout")]


@pytest.mark.parametrize("method, path", PRIVATE)
def test_logged_out_visitors_are_sent_to_login(client, method, path):
    r = client.open(path, method=method)
    assert r.status_code == 302
    assert r.headers["Location"].startswith("/login?next=")


def test_wrong_password_gets_the_same_message_as_an_unknown_user(client, login):
    login("ada")
    wrong = client.post("/login", data={"username": "ada", "password": "nope"})
    unknown = client.post("/login", data={"username": "zed", "password": "nope"})
    assert wrong.status_code == unknown.status_code == 401
    assert "Wrong username or password." in wrong.text and "Wrong username or password." in unknown.text


def test_added_note_is_listed_and_escaped(login):
    ada = login("ada")
    ada.post("/notes", data={"text": "<b>tea</b>"})
    assert "<li>&lt;b&gt;tea&lt;/b&gt;</li>" in ada.get("/").text


def test_editing_someone_elses_note_is_a_404(app, login):
    ada, bob = login("ada"), login("bob")
    ada.post("/notes", data={"text": "Ada's plan"})
    assert bob.post("/notes/1/edit", data={"text": "hacked"}).status_code == 404
    with app.app_context():
        assert db.session.get(Note, 1).text == "Ada's plan"


def test_a_form_without_a_csrf_token_is_refused(app, client):
    app.config["WTF_CSRF_ENABLED"] = True
    assert client.post("/login", data={"username": "ada", "password": "x"}).status_code == 400
