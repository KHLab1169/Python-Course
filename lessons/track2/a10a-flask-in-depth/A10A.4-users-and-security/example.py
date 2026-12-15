# pip install flask flask-sqlalchemy flask-login flask-wtf, then run: python try_it.py
# --- notes/__init__.py ---
from flask import Flask

from .config import Config
from .extensions import csrf, db, login_manager


def create_app(config_class=Config):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(config_class)
    app.config.from_prefixed_env()
    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)

    from . import models  # noqa: F401
    from .auth import auth
    from .pages import pages

    app.register_blueprint(auth)
    app.register_blueprint(pages)
    return app
# --- notes/config.py ---
class Config:
    SECRET_KEY = "dev-only-change-me"  # production: FLASK_SECRET_KEY
    SQLALCHEMY_DATABASE_URI = "sqlite:///notes.db"
    SESSION_COOKIE_SAMESITE = "Lax"


class ProductionConfig(Config):
    SESSION_COOKIE_SECURE = True  # only sent over HTTPS
    REMEMBER_COOKIE_SECURE = True


class TestingConfig(Config):
    TESTING = True
    SECRET_KEY = "testing"
    SQLALCHEMY_DATABASE_URI = "sqlite://"
    WTF_CSRF_ENABLED = False  # tests post forms directly; one test turns it back on
# --- notes/extensions.py ---
from flask_login import LoginManager
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import CSRFProtect
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


db = SQLAlchemy(model_class=Base)
login_manager = LoginManager()
login_manager.login_view = "auth.login"
csrf = CSRFProtect()
# --- notes/models.py ---
from flask_login import UserMixin
from sqlalchemy import ForeignKey, String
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


class Note(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    text: Mapped[str] = mapped_column(String(500))
    owner_id: Mapped[int] = mapped_column(ForeignKey("user.id"))


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))
# --- notes/auth.py ---
from flask import Blueprint, redirect, render_template_string, request, url_for
from flask_login import login_required, login_user, logout_user
from sqlalchemy import select

from .extensions import db
from .models import User

auth = Blueprint("auth", __name__)

LOGIN = """<h1>Log in</h1>
{% if error %}<p class="error">{{ error }}</p>{% endif %}
<form method="post">
  <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
  <input name="username" value="{{ username }}"> <input name="password" type="password">
  <button>Log in</button>
</form>"""


def safe_next(target):
    """Only paths on this site: /notes is fine; //evil.example and https://... are not."""
    if not target or not target.startswith("/") or target.startswith("//"):
        return url_for("pages.index")
    if "\\" in target or not target.isprintable():  # browsers read \\ as / and drop tabs and newlines
        return url_for("pages.index")
    return target


@auth.route("/login", methods=["GET", "POST"])
def login():
    username = request.form.get("username", "").strip()
    if request.method == "POST":
        user = db.session.scalar(select(User).where(User.username == username))
        if user and user.check_password(request.form.get("password", "")):
            login_user(user)
            return redirect(safe_next(request.args.get("next")))
        error = "Wrong username or password."
        return render_template_string(LOGIN, error=error, username=username), 401
    return render_template_string(LOGIN, error=None, username="")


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
<ul>{% for note in notes %}<li>{{ note.text }}</li>{% endfor %}</ul>
<form method="post" action="{{ url_for('pages.add') }}">
  <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
  <input name="text"> <button>Add</button>
</form>
<form method="post" action="{{ url_for('auth.logout') }}">
  <input type="hidden" name="csrf_token" value="{{ csrf_token() }}"><button>Log out</button>
</form>"""


def own_note_or_404(note_id):
    note = db.get_or_404(Note, note_id)
    if note.owner_id != current_user.id:
        abort(404)  # not 403: don't reveal that the note exists
    return note


@pages.get("/")
@login_required
def index():
    notes = db.session.scalars(select(Note).where(Note.owner_id == current_user.id).order_by(Note.id))
    return render_template_string(PAGE, notes=notes)


@pages.post("/notes")
@login_required
def add():
    text = request.form.get("text", "").strip()
    if not 1 <= len(text) <= 500:
        return "A note must be 1 to 500 characters.", 400
    db.session.add(Note(text=text, owner_id=current_user.id))
    db.session.commit()
    return redirect(url_for(".index"))


@pages.post("/notes/<int:note_id>/edit")
@login_required
def edit(note_id):
    note = own_note_or_404(note_id)
    text = request.form.get("text", "").strip()
    if not 1 <= len(text) <= 500:
        return "A note must be 1 to 500 characters.", 400
    note.text = text
    db.session.commit()
    return redirect(url_for(".index"))
# --- wsgi.py ---
# What a production server loads, for example: gunicorn "wsgi:app". The secure-cookie settings apply
# only here; try_it.py below uses TestingConfig.
from notes import create_app
from notes.config import ProductionConfig

app = create_app(ProductionConfig)
# --- try_it.py ---
import re

from notes import create_app
from notes.config import TestingConfig
from notes.extensions import db
from notes.models import User

app = create_app(TestingConfig)
app.config["WTF_CSRF_ENABLED"] = True  # on, as in production
with app.app_context():
    db.create_all()
    for name, password in [("ada", "correct horse battery"), ("bob", "staple tea kettle 42")]:
        user = User(username=name)
        user.set_password(password)
        db.session.add(user)
    db.session.commit()
    print("Stored hash starts:", db.session.get(User, 1).password_hash.split("$")[0])


def token(client, address):
    return re.search(r'name="csrf_token" value="([^"]+)"', client.get(address).text).group(1)


def log_in(client, username, password, next_page=""):
    data = {"username": username, "password": password, "csrf_token": token(client, "/login")}
    return client.post("/login" + next_page, data=data)


ada, bob = app.test_client(), app.test_client()
print("Logged out, GET /:", ada.get("/").status_code, ada.get("/").headers["Location"])
print("No CSRF token:", ada.post("/login", data={"username": "ada", "password": "x"}).status_code)
for name, password in [("ada", "wrong"), ("nobody", "wrong")]:
    r = log_in(ada, name, password)
    print(f"Log in as {name}:", r.status_code, re.findall(r'class="error">(.*?)<', r.text))
r = log_in(ada, "ada", "correct horse battery", "?next=//evil.example")
print("Good login, next=//evil.example:", r.status_code, "to", r.headers["Location"])

ada.post("/notes", data={"text": "Ada's secret plan", "csrf_token": token(ada, "/")})
log_in(bob, "bob", "staple tea kettle 42")
print("Bob edits Ada's note:", bob.post("/notes/1/edit", data={"text": "ha", "csrf_token": token(bob, "/")}).status_code)
print("Ada edits it:", ada.post("/notes/1/edit", data={"text": "Plan B", "csrf_token": token(ada, "/")}).status_code)
print("Bob's page:", re.findall(r"<li>(.*?)</li>", bob.get("/").text))
print("Ada's page:", re.findall(r"<li>(.*?)</li>", ada.get("/").text))
