# Uses notes/ from lesson A10A.4.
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

from conftest import PASSWORD
from notes.extensions import db
from notes.models import Note, User

PRIVATE = [("GET", "/"), ("POST", "/notes"), ("POST", "/notes/1/edit"), ("POST", "/logout")]


@pytest.mark.parametrize("method, path", PRIVATE)
def test_logged_out_visitors_are_sent_to_login(client, method, path):
    r = client.open(path, method=method)
    assert r.status_code == 302
    assert r.headers["Location"].startswith("/login?next=")


def test_login_page_shows_an_empty_form(client):
    r = client.get("/login")
    assert r.status_code == 200
    assert 'class="error"' not in r.text


@pytest.mark.parametrize(
    "next_page, location",
    [("", "/"), ("?next=/somewhere", "/somewhere"), ("?next=//evil.example", "/"), ("?next=/%09/evil.example", "/")],
)
def test_good_login_follows_only_safe_next(app, client, next_page, location):
    with app.app_context():
        user = User(username="ada")
        user.set_password(PASSWORD)
        db.session.add(user)
        db.session.commit()
    r = client.post("/login" + next_page, data={"username": "ada", "password": PASSWORD})
    assert r.status_code == 302
    assert r.headers["Location"] == location


@pytest.mark.parametrize("username, password", [("ada", "wrong password"), ("zed", PASSWORD)])
def test_failed_logins_get_one_message(client, login, username, password):
    login("ada")
    r = client.post("/login", data={"username": username, "password": password})
    assert r.status_code == 401
    assert "Wrong username or password." in r.text
    assert f'value="{username}"' in r.text


def test_logout_ends_the_session(login):
    ada = login("ada")
    assert ada.post("/logout").status_code == 302
    assert ada.get("/").status_code == 302


def test_added_note_is_stored_for_its_owner(app, login):
    login("bob")
    ada = login("ada")
    r = ada.post("/notes", data={"text": "Buy oolong"})
    assert r.status_code == 302 and r.headers["Location"] == "/"
    with app.app_context():
        note = db.session.get(Note, 1)
        assert note.text == "Buy oolong"
        assert db.session.get(User, note.owner_id).username == "ada"


def test_note_text_is_escaped(login):
    ada = login("ada")
    ada.post("/notes", data={"text": "<script>alert(1)</script>"})
    page = ada.get("/").text
    assert "<script>" not in page
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in page


def test_people_only_see_their_own_notes(login):
    ada, bob = login("ada"), login("bob")
    ada.post("/notes", data={"text": "Ada's plan"})
    assert "Ada&#39;s plan" in ada.get("/").text
    assert "<li>" not in bob.get("/").text


@pytest.mark.parametrize("text", ["", "   ", "x" * 501])
@pytest.mark.parametrize("path", ["/notes", "/notes/1/edit"])
def test_bad_note_text_is_refused(app, login, path, text):
    ada = login("ada")
    ada.post("/notes", data={"text": "original"})
    assert ada.post(path, data={"text": text}).status_code == 400
    with app.app_context():
        assert [n.text for n in db.session.scalars(db.select(Note))] == ["original"]


def test_editing_your_own_note(app, login):
    ada = login("ada")
    ada.post("/notes", data={"text": "Plan A"})
    assert ada.post("/notes/1/edit", data={"text": "Plan B"}).status_code == 302
    with app.app_context():
        assert db.session.get(Note, 1).text == "Plan B"


def test_editing_someone_elses_note_is_a_404(app, login):
    ada, bob = login("ada"), login("bob")
    ada.post("/notes", data={"text": "Ada's plan"})
    assert bob.post("/notes/1/edit", data={"text": "hacked"}).status_code == 404
    with app.app_context():
        assert db.session.get(Note, 1).text == "Ada's plan"


def test_editing_a_missing_note_is_a_404(login):
    assert login("ada").post("/notes/9/edit", data={"text": "x"}).status_code == 404


def test_a_form_without_a_csrf_token_is_refused(app, client):
    app.config["WTF_CSRF_ENABLED"] = True
    assert client.post("/login", data={"username": "ada", "password": "x"}).status_code == 400
