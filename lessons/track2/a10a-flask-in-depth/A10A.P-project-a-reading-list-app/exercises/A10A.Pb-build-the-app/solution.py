# --- shelf/__init__.py ---
from flask import Flask
from sqlalchemy import text

from .config import Config
from .extensions import csrf, db, login_manager, migrate


def create_app(config_class=Config):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(config_class)
    app.config.from_prefixed_env()
    if app.config["SECRET_KEY"] == Config.SECRET_KEY and not (app.debug or app.testing):
        raise RuntimeError("Set FLASK_SECRET_KEY: the built-in key is public and only for development")
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    csrf.init_app(app)

    from . import models  # noqa: F401
    from .auth import auth
    from .books import books

    app.register_blueprint(auth)
    app.register_blueprint(books)

    @app.get("/health")
    def health():
        try:
            db.session.execute(text("select 1"))
        except Exception:  # noqa: BLE001  (any database failure means unhealthy)
            return {"status": "database unavailable"}, 503
        return {"status": "ok"}

    return app
# --- shelf/config.py ---
class Config:
    SECRET_KEY = "dev-only-change-me"  # public: create_app refuses it outside debug and testing
    SQLALCHEMY_DATABASE_URI = "sqlite:///shelf.db"
    SESSION_COOKIE_SAMESITE = "Lax"


class TestingConfig(Config):
    TESTING = True
    SECRET_KEY = "testing"
    SQLALCHEMY_DATABASE_URI = "sqlite://"
    WTF_CSRF_ENABLED = False
# --- shelf/extensions.py ---
from flask_login import LoginManager
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import CSRFProtect
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


db = SQLAlchemy(model_class=Base)
migrate = Migrate()
login_manager = LoginManager()
login_manager.login_view = "auth.login"
csrf = CSRFProtect()
# --- shelf/models.py ---
from flask_login import UserMixin
from sqlalchemy import ForeignKey, Index, String, func
from sqlalchemy.orm import Mapped, mapped_column
from werkzeug.security import check_password_hash, generate_password_hash

from .extensions import db, login_manager


class User(UserMixin, db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(20), unique=True)
    password_hash: Mapped[str] = mapped_column(String(200))

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


# Unique ignoring capitals in the database too, not only in the register route: two sign-ups at the
# same moment can't both pass the route's check and end up as "ada" and "Ada".
Index("uq_user_username_lower", func.lower(User.username), unique=True)


class Book(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    owner_id: Mapped[int] = mapped_column(ForeignKey("user.id"), index=True)
    title: Mapped[str] = mapped_column(String(200))
    author: Mapped[str] = mapped_column(String(100))
    status: Mapped[str] = mapped_column(String(10))
    rating: Mapped[int | None]


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))
# --- shelf/rules.py ---
STATUSES = ("reading", "to-read", "done")


def check_book(title, author, status, rating=""):
    """Check a submitted book. Returns (cleaned values, problems): problems maps a field to its message."""
    title, author, status, rating = title.strip(), author.strip(), status.strip(), rating.strip()
    problems = {}
    if not 1 <= len(title) <= 200:
        problems["title"] = "The title must be 1 to 200 characters."
    if not 1 <= len(author) <= 100:
        problems["author"] = "The author must be 1 to 100 characters."
    if status not in STATUSES:
        problems["status"] = "Choose reading, to read or done."
    stars = None
    if rating:
        if status != "done":
            problems["rating"] = "Only finished books can be rated."
        elif rating not in ("1", "2", "3", "4", "5"):
            problems["rating"] = "The rating must be a whole number from 1 to 5."
        else:
            stars = int(rating)
    return {"title": title, "author": author, "status": status, "rating": stars}, problems


def same_book(a_title, a_author, b_title, b_author):
    return (a_title.casefold(), a_author.casefold()) == (b_title.casefold(), b_author.casefold())
# --- shelf/auth.py ---
from flask import Blueprint, redirect, render_template_string, request, url_for
from flask_login import login_required, login_user, logout_user
from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError

from .extensions import db
from .models import User

auth = Blueprint("auth", __name__)

FORM = """<!doctype html><title>{{ title }}</title><h1>{{ title }}</h1>
{% if error %}<p class="error">{{ error }}</p>{% endif %}
<form method="post">
  <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
  <label>Username <input name="username" value="{{ username }}"></label>
  <label>Password <input name="password" type="password"></label>
  <button>{{ title }}</button>
</form>"""


def safe_next(target):
    if not target or not target.startswith("/") or target.startswith("//"):
        return url_for("books.index")
    if "\\" in target or not target.isprintable():  # browsers read \\ as / and drop tabs and newlines
        return url_for("books.index")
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
        try:
            db.session.commit()
        except IntegrityError:  # someone registered the name after the check above
            db.session.rollback()
            error = "That username is taken."
            return render_template_string(FORM, title="Register", error=error, username=username), 400
        login_user(user)
        return redirect(url_for("books.index"))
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
# --- shelf/books.py ---
from flask import Blueprint, abort, redirect, render_template_string, request, url_for
from flask_login import current_user, login_required
from sqlalchemy import func, select

from .extensions import db
from .models import Book
from .rules import STATUSES, check_book, same_book

books = Blueprint("books", __name__)
GROUPS = {"reading": "Reading", "to-read": "To read", "done": "Done"}

PAGE = """<!doctype html><title>My books</title>
<h1>{{ current_user.username }}'s books</h1>
{% for status, label in groups.items() %}
<h2>{{ label }}</h2>
<ul id="{{ status }}">{% for book in shelves[status] %}
  <li><span class="book">{{ book.title }} by {{ book.author }}{% if book.rating %} ({{ book.rating }}/5){% endif %}</span>
    <form method="post" action="{{ url_for('books.change', book_id=book.id) }}">
      <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
      <select name="status">{% for s, l in groups.items() %}<option value="{{ s }}" {% if s == book.status %}selected{% endif %}>{{ l }}</option>{% endfor %}</select>
      <input name="rating" value="{{ book.rating or '' }}" size="1"><button>Save</button>
    </form>
    <form method="post" action="{{ url_for('books.delete', book_id=book.id) }}">
      <input type="hidden" name="csrf_token" value="{{ csrf_token() }}"><button>Delete</button>
    </form></li>{% endfor %}
</ul>{% endfor %}
<h2>Add a book</h2>
<form method="post" action="{{ url_for('books.add') }}">
  <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
  <label>Title <input name="title" value="{{ form.title }}"></label>
  <label>Author <input name="author" value="{{ form.author }}"></label>
  <select name="status">{% for s, l in groups.items() %}<option value="{{ s }}" {% if s == form.status %}selected{% endif %}>{{ l }}</option>{% endfor %}</select>
  <input name="rating" value="{{ form.rating }}" size="1">
  <button>Add</button>
</form>
{% for field, message in problems.items() %}<p class="error" id="{{ field }}-error">{{ message }}</p>{% endfor %}
<form method="post" action="{{ url_for('auth.logout') }}">
  <input type="hidden" name="csrf_token" value="{{ csrf_token() }}"><button>Log out</button>
</form>"""

EMPTY_FORM = {"title": "", "author": "", "status": "to-read", "rating": ""}


def my_books():
    query = select(Book).where(Book.owner_id == current_user.id).order_by(func.lower(Book.title), Book.id)
    return db.session.scalars(query).all()


def render_list(form=EMPTY_FORM, problems=None, status=200):
    shelves = {s: [] for s in STATUSES}
    for book in my_books():
        shelves[book.status].append(book)
    page = render_template_string(PAGE, groups=GROUPS, shelves=shelves, form=form, problems=problems or {})
    return page, status


def my_book_or_404(book_id):
    book = db.get_or_404(Book, book_id)
    if book.owner_id != current_user.id:
        abort(404)
    return book


def submitted(*fields):
    return {field: request.form.get(field, "") for field in fields}


@books.get("/")
@login_required
def index():
    return render_list()


@books.post("/books")
@login_required
def add():
    form = submitted("title", "author", "status", "rating")
    values, problems = check_book(**form)
    if not problems and any(same_book(values["title"], values["author"], b.title, b.author) for b in my_books()):
        problems["title"] = "That book is already on your list."
    if problems:
        return render_list(form, problems, 400)
    db.session.add(Book(owner_id=current_user.id, **values))
    db.session.commit()
    return redirect(url_for(".index"))


@books.post("/books/<int:book_id>/status")
@login_required
def change(book_id):
    book = my_book_or_404(book_id)
    form = submitted("status", "rating")
    values, problems = check_book(book.title, book.author, **form)
    if problems:
        return render_list(problems=problems, status=400)
    book.status, book.rating = values["status"], values["rating"]  # leaving done clears the rating
    db.session.commit()
    return redirect(url_for(".index"))


@books.post("/books/<int:book_id>/delete")
@login_required
def delete(book_id):
    db.session.delete(my_book_or_404(book_id))
    db.session.commit()
    return redirect(url_for(".index"))
# --- tests/conftest.py ---
import pytest

from shelf import create_app
from shelf.config import TestingConfig
from shelf.extensions import db
from shelf.models import Book, User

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
    def log_in_as(username):
        with app.app_context():
            user = User(username=username)
            user.set_password(PASSWORD)
            db.session.add(user)
            db.session.commit()
        client = app.test_client()
        assert client.post("/login", data={"username": username, "password": PASSWORD}).status_code == 302
        return client

    return log_in_as


@pytest.fixture
def stored(app):
    """stored() lists (owner, title, author, status, rating) for every book in the database."""

    def rows():
        with app.app_context():
            books = db.session.scalars(db.select(Book).order_by(Book.id))
            return [(db.session.get(User, b.owner_id).username, b.title, b.author, b.status, b.rating) for b in books]

    return rows


def add(client, title="Dune", author="Frank Herbert", status="to-read", rating=""):
    return client.post("/books", data={"title": title, "author": author, "status": status, "rating": rating})
# --- tests/test_access.py ---
import pytest

from conftest import PASSWORD
from shelf import create_app

PRIVATE = [
    ("GET", "/"),
    ("POST", "/books"),
    ("POST", "/books/1/status"),
    ("POST", "/books/1/delete"),
    ("POST", "/logout"),
]


@pytest.mark.parametrize("method, path", PRIVATE)
def test_logged_out_visitors_go_to_login(client, method, path):
    r = client.open(path, method=method)
    assert r.status_code == 302 and r.headers["Location"].startswith("/login?next=")


def test_register_log_out_and_back_in(client):
    assert client.get("/register").status_code == 200
    r = client.post("/register", data={"username": "ada", "password": PASSWORD})
    assert r.status_code == 302 and client.get("/").status_code == 200
    client.post("/logout")
    assert client.get("/").status_code == 302
    assert client.get("/login").status_code == 200
    r = client.post("/login?next=//evil.example", data={"username": "ada", "password": PASSWORD})
    assert r.headers["Location"] == "/"
    client.post("/logout")
    r = client.post("/login?next=/%09/evil.example", data={"username": "ada", "password": PASSWORD})
    assert r.headers["Location"] == "/"  # a tab: browsers would drop it and go to //evil.example
    client.post("/logout")
    r = client.post("/login?next=/books", data={"username": "ADA", "password": PASSWORD})
    assert r.headers["Location"] == "/books"  # names are unique ignoring capitals, so ADA is ada


@pytest.mark.parametrize(
    "username, password, message",
    [("ab", PASSWORD, "3 to 20"), ("ada!", PASSWORD, "3 to 20"), ("ada", "short", "12 characters")],
)
def test_registration_rules(client, username, password, message):
    r = client.post("/register", data={"username": username, "password": password})
    assert r.status_code == 400 and message in r.text


def test_taken_name_ignoring_capitals(client, login):
    login("ada")
    r = client.post("/register", data={"username": "Ada", "password": PASSWORD})
    assert r.status_code == 400 and "taken" in r.text


def test_the_database_refuses_a_name_differing_only_in_capitals(app, login):
    from sqlalchemy.exc import IntegrityError

    from shelf.extensions import db
    from shelf.models import User

    login("ada")
    with app.app_context():
        db.session.add(User(username="ADA", password_hash="x"))
        with pytest.raises(IntegrityError):
            db.session.commit()


def test_failed_login_gets_one_message(client, login):
    login("ada")
    for username, password in [("ada", "wrong password"), ("zed", PASSWORD)]:
        r = client.post("/login", data={"username": username, "password": password})
        assert r.status_code == 401 and "Wrong username or password." in r.text


def test_csrf_is_on_outside_tests(app, client):
    app.config["WTF_CSRF_ENABLED"] = True
    assert client.post("/register", data={"username": "ada", "password": PASSWORD}).status_code == 400


def test_the_public_key_is_refused_in_production(monkeypatch):
    from shelf.config import Config

    monkeypatch.delenv("FLASK_SECRET_KEY", raising=False)
    monkeypatch.delenv("FLASK_DEBUG", raising=False)
    with pytest.raises(RuntimeError, match="FLASK_SECRET_KEY"):
        create_app(Config)
    monkeypatch.setenv("FLASK_SECRET_KEY", "a-real-secret")
    assert create_app(Config).config["SECRET_KEY"] == "a-real-secret"


def test_health(client):
    assert client.get("/health").get_json() == {"status": "ok"}


def test_health_without_a_database(app, client, monkeypatch):
    from shelf.extensions import db

    def broken(*args, **kwargs):
        raise RuntimeError("database is down")

    with app.app_context():
        monkeypatch.setattr(db.session, "execute", broken)
        r = client.get("/health")
    assert r.status_code == 503
# --- tests/test_books.py ---
import re

import pytest

from conftest import add


def groups(page):
    return {
        status: re.findall(r'<span class="book">(.*?)</span>', body)
        for status, body in re.findall(r'<ul id="([^"]+)">(.*?)</ul>', page, re.S)
    }


def test_add_a_book(login, stored):
    ada = login("ada")
    r = add(ada)
    assert r.status_code == 302 and r.headers["Location"] == "/"
    assert stored() == [("ada", "Dune", "Frank Herbert", "to-read", None)]


def test_add_a_finished_book_with_a_rating(login, stored):
    add(login("ada"), status="done", rating="5")
    assert stored()[0][3:] == ("done", 5)


@pytest.mark.parametrize(
    "fields, error_id",
    [({"title": ""}, "title-error"), ({"author": " "}, "author-error"),
     ({"status": "finished"}, "status-error"), ({"rating": "4"}, "rating-error")],
)
def test_bad_books_come_back_with_the_form(login, stored, fields, error_id):
    ada = login("ada")
    r = add(ada, **{"title": "Dune", **fields})
    assert r.status_code == 400 and f'id="{error_id}"' in r.text
    assert 'value="Frank Herbert"' in r.text or fields.get("author") == " "
    assert stored() == []


def test_duplicates_are_refused_per_person(login, stored):
    ada, bob = login("ada"), login("bob")
    add(ada)
    r = add(ada, title="DUNE", author="frank herbert")
    assert r.status_code == 400 and "already on your list" in r.text
    assert add(bob).status_code == 302
    assert [row[0] for row in stored()] == ["ada", "bob"]


def test_three_groups_sorted_by_title(login):
    ada = login("ada")
    for title, status, rating in [("zen", "done", "4"), ("Anna", "reading", ""), ("emma", "to-read", ""),
                                  ("Brave", "done", ""), ("Cosmos", "reading", "")]:
        add(ada, title=title, author="Someone", status=status, rating=rating)
    page = ada.get("/").text
    assert re.findall(r"<h2>(.*?)</h2>", page)[:3] == ["Reading", "To read", "Done"]
    assert groups(page) == {
        "reading": ["Anna by Someone", "Cosmos by Someone"],
        "to-read": ["emma by Someone"],
        "done": ["Brave by Someone", "zen by Someone (4/5)"],
    }


def test_people_only_see_their_own_books(login):
    ada, bob = login("ada"), login("bob")
    add(ada)
    assert groups(bob.get("/").text) == {"reading": [], "to-read": [], "done": []}


def test_text_is_escaped(login):
    ada = login("ada")
    add(ada, title="<script>alert(1)</script>")
    page = ada.get("/").text
    assert "<script>" not in page and "&lt;script&gt;alert(1)&lt;/script&gt;" in page


def test_finishing_and_rating_a_book(login, stored):
    ada = login("ada")
    add(ada)
    assert ada.post("/books/1/status", data={"status": "done", "rating": "4"}).status_code == 302
    assert stored()[0][3:] == ("done", 4)


def test_leaving_done_clears_the_rating(login, stored):
    ada = login("ada")
    add(ada, status="done", rating="4")
    ada.post("/books/1/status", data={"status": "reading", "rating": ""})
    assert stored()[0][3:] == ("reading", None)


@pytest.mark.parametrize("data", [{"status": "reading", "rating": "3"}, {"status": "done", "rating": "9"}, {}])
def test_bad_status_changes_are_refused(login, stored, data):
    ada = login("ada")
    add(ada)
    assert ada.post("/books/1/status", data=data).status_code == 400
    assert stored()[0][3:] == ("to-read", None)


def test_delete_own_book(login, stored):
    ada = login("ada")
    add(ada)
    assert ada.post("/books/1/delete").status_code == 302
    assert stored() == []


@pytest.mark.parametrize("action, data", [("status", {"status": "done", "rating": "1"}), ("delete", {})])
def test_other_peoples_books_are_404_and_unchanged(login, stored, action, data):
    ada, bob = login("ada"), login("bob")
    add(ada)
    assert bob.post(f"/books/1/{action}", data=data).status_code == 404
    assert stored() == [("ada", "Dune", "Frank Herbert", "to-read", None)]


def test_missing_book_is_404(login):
    assert login("ada").post("/books/9/delete").status_code == 404
