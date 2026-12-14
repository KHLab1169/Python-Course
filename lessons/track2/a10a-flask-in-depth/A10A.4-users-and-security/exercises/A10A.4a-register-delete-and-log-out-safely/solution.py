# Uses notes/ from lesson A10A.4. Replace auth.py and pages.py with these.
# --- notes/auth.py ---
from flask import Blueprint, redirect, render_template_string, request, url_for
from flask_login import login_required, login_user, logout_user
from sqlalchemy import func, select

from .extensions import db
from .models import User

auth = Blueprint("auth", __name__)

FORM = """<h1>{{ title }}</h1>
{% if error %}<p class="error">{{ error }}</p>{% endif %}
<form method="post">
  <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
  <input name="username" value="{{ username }}"> <input name="password" type="password">
  <button>{{ title }}</button>
</form>"""


def safe_next(target):
    if not target or not target.startswith("/") or target.startswith("//"):
        return url_for("pages.index")
    if "\\" in target or not target.isprintable():  # browsers read \\ as / and drop tabs and newlines
        return url_for("pages.index")
    return target


def registration_error(username, password):
    if not (username.isalnum() and 3 <= len(username) <= 20):
        return "Usernames are 3 to 20 letters or digits."
    if db.session.scalar(select(User).where(func.lower(User.username) == username.lower())):
        return "That username is taken."
    if len(password) < 12:
        return "Passwords must be at least 12 characters."
    return None


@auth.route("/register", methods=["GET", "POST"])
def register():
    username = request.form.get("username", "").strip()
    if request.method == "POST":
        password = request.form.get("password", "")
        error = registration_error(username, password)
        if error:
            return render_template_string(FORM, title="Register", error=error, username=username), 400
        user = User(username=username)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        login_user(user)
        return redirect(url_for("pages.index"))
    return render_template_string(FORM, title="Register", error=None, username="")


@auth.route("/login", methods=["GET", "POST"])
def login():
    username = request.form.get("username", "").strip()
    if request.method == "POST":
        user = db.session.scalar(select(User).where(func.lower(User.username) == username.lower()))
        if user and user.check_password(request.form.get("password", "")):
            login_user(user)
            return redirect(safe_next(request.args.get("next")))
        error = "Wrong username or password."
        return render_template_string(FORM, title="Log in", error=error, username=username), 401
    return render_template_string(FORM, title="Log in", error=None, username="")


@auth.post("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("auth.login"))
# --- notes/pages.py ---
from flask import Blueprint, abort, redirect, render_template_string, request, url_for
from flask_login import current_user, login_required
from sqlalchemy import select

from .extensions import db
from .models import Note

pages = Blueprint("pages", __name__)

PAGE = """<h1>{{ current_user.username }}'s notes</h1>
<ul>{% for note in notes %}<li>{{ note.text }}</li>{% endfor %}</ul>"""


def own_note_or_404(note_id):
    note = db.get_or_404(Note, note_id)
    if note.owner_id != current_user.id:
        abort(404)
    return note


def checked_text():
    text = request.form.get("text", "").strip()
    if not 1 <= len(text) <= 500:
        abort(400, "A note must be 1 to 500 characters.")
    return text


@pages.get("/")
@login_required
def index():
    notes = db.session.scalars(select(Note).where(Note.owner_id == current_user.id).order_by(Note.id))
    return render_template_string(PAGE, notes=notes)


@pages.post("/notes")
@login_required
def add():
    db.session.add(Note(text=checked_text(), owner_id=current_user.id))
    db.session.commit()
    return redirect(url_for(".index"))


@pages.post("/notes/<int:note_id>/edit")
@login_required
def edit(note_id):
    note = own_note_or_404(note_id)
    note.text = checked_text()
    db.session.commit()
    return redirect(url_for(".index"))


@pages.post("/notes/<int:note_id>/delete")
@login_required
def delete(note_id):
    db.session.delete(own_note_or_404(note_id))
    db.session.commit()
    return redirect(url_for(".index"))
# --- test_auth.py ---
import pytest

from notes import create_app
from notes.config import TestingConfig
from notes.extensions import db
from notes.models import Note, User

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


def register(client, username="ada", password=PASSWORD):
    return client.post("/register", data={"username": username, "password": password})


def test_register_logs_in_and_redirects(client):
    r = register(client)
    assert r.status_code == 302 and r.headers["Location"] == "/"
    assert "<h1>ada's notes</h1>" in client.get("/").text


@pytest.mark.parametrize(
    "username, password, message",
    [
        ("ab", PASSWORD, "3 to 20 letters or digits"),
        ("a" * 21, PASSWORD, "3 to 20 letters or digits"),
        ("ada lovelace", PASSWORD, "3 to 20 letters or digits"),
        ("ada", "short", "at least 12 characters"),
    ],
)
def test_registration_rules(client, username, password, message):
    r = register(client, username, password)
    assert r.status_code == 400
    assert message in r.text


def test_a_taken_name_in_other_capitals_is_refused(app, client):
    register(client)
    r = register(app.test_client(), "ADA")
    assert r.status_code == 400
    assert "taken" in r.text


def test_password_is_stored_only_as_a_hash(app, client):
    register(client)
    with app.app_context():
        user = db.session.scalar(db.select(User))
        assert PASSWORD not in user.password_hash
        assert user.check_password(PASSWORD)
        assert not user.check_password("a wrong password")


def test_log_out_then_log_back_in(app, client):
    register(client)
    client.post("/logout")
    assert client.get("/").status_code == 302
    r = client.post("/login", data={"username": "ada", "password": PASSWORD})
    assert r.status_code == 302
    assert client.get("/").status_code == 200


def test_logout_is_not_a_get(client):
    register(client)
    assert client.get("/logout").status_code == 405


def test_delete_own_note(app, client):
    register(client)
    client.post("/notes", data={"text": "Buy oolong"})
    assert client.post("/notes/1/delete").status_code == 302
    with app.app_context():
        assert db.session.get(Note, 1) is None


def test_cannot_delete_someone_elses_note(app, client):
    register(client)
    client.post("/notes", data={"text": "Ada's note"})
    bo = app.test_client()
    register(bo, "bob")
    assert bo.post("/notes/1/delete").status_code == 404
    with app.app_context():
        assert db.session.get(Note, 1) is not None


def test_a_form_without_a_csrf_token_is_refused(app, client):
    app.config["WTF_CSRF_ENABLED"] = True
    assert register(client).status_code == 400
    with app.app_context():
        assert db.session.scalar(db.select(User)) is None
