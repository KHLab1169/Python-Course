# --- app.py ---
from flask import Flask, flash, redirect, render_template, request, url_for

app = Flask(__name__)
app.secret_key = "dev-only-change-me"


def check(form):
    errors = {}
    if not form["name"]:
        errors["name"] = "Please enter your name."
    local, at, domain = form["email"].rpartition("@")
    if not (at and local and "." in domain.strip(".")):
        errors["email"] = "Please enter an email address like name@example.com."
    if not 10 <= len(form["message"]) <= 500:
        errors["message"] = "The message must be 10 to 500 characters long."
    return errors


@app.get("/")
def home():
    return render_template("home.html")


@app.route("/contact", methods=["GET", "POST"])
def contact():
    form = {"name": "", "email": "", "message": ""}
    errors = {}
    if request.method == "POST":
        form = {key: request.form.get(key, "").strip() for key in form}
        errors = check(form)
        if not errors:
            flash(f"Thanks, {form['name']}, we'll reply to {form['email']}.")
            return redirect(url_for("home"))
        return render_template("contact.html", form=form, errors=errors), 400
    return render_template("contact.html", form=form, errors=errors)


# --- templates/base.html ---
<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>{% block title %}Contact{% endblock %}</title></head>
<body>
  {% for message in get_flashed_messages() %}<p class="flash">{{ message }}</p>{% endfor %}
  {% block content %}{% endblock %}
</body>
</html>
# --- templates/home.html ---
{% extends "base.html" %}
{% block content %}<h1>Welcome</h1><p><a href="{{ url_for('contact') }}">Contact us</a></p>{% endblock %}
# --- templates/contact.html ---
{% extends "base.html" %}
{% block content %}
<h1>Contact us</h1>
<form method="post" action="{{ url_for('contact') }}">
  <label>Name <input name="name" value="{{ form.name }}"></label>
  {% if errors.name %}<p class="error" id="name-error">{{ errors.name }}</p>{% endif %}
  <label>Email <input name="email" value="{{ form.email }}"></label>
  {% if errors.email %}<p class="error" id="email-error">{{ errors.email }}</p>{% endif %}
  <label>Message <textarea name="message">{{ form.message }}</textarea></label>
  {% if errors.message %}<p class="error" id="message-error">{{ errors.message }}</p>{% endif %}
  <button>Send</button>
</form>
{% endblock %}
# --- test_contact.py ---
import pytest

from app import app

GOOD = {"name": "Ada", "email": "ada@example.com", "message": "Hello, is the shop open on Sunday?"}


@pytest.fixture
def client():
    return app.test_client()


def test_get_shows_an_empty_form(client):
    r = client.get("/contact")
    assert r.status_code == 200
    assert 'value=""' in r.text
    assert 'class="error"' not in r.text


@pytest.mark.parametrize(
    "field, value, error_id",
    [
        ("name", "   ", "name-error"),
        ("email", "ada.example.com", "email-error"),
        ("email", "@example.com", "email-error"),
        ("email", "ada@localhost", "email-error"),
        ("message", "Too short", "message-error"),
        ("message", "x" * 501, "message-error"),
    ],
)
def test_wrong_input_is_refused_with_a_message(client, field, value, error_id):
    r = client.post("/contact", data={**GOOD, field: value})
    assert r.status_code == 400
    assert f'id="{error_id}"' in r.text
    assert r.text.count('class="error"') == 1


def test_input_is_kept_after_an_error(client):
    r = client.post("/contact", data={**GOOD, "email": "nope"})
    assert 'value="Ada"' in r.text
    assert 'value="nope"' in r.text
    assert "Hello, is the shop open on Sunday?</textarea>" in r.text


def test_good_message_redirects_home(client):
    r = client.post("/contact", data=GOOD)
    assert r.status_code == 302
    assert r.headers["Location"] == "/"


def test_flash_is_shown_once(client):
    r = client.post("/contact", data=GOOD, follow_redirects=True)
    assert "Thanks, Ada, we&#39;ll reply to ada@example.com." in r.text
    assert 'class="flash"' not in client.get("/").text


def test_a_script_in_the_name_is_shown_as_text(client):
    r = client.post("/contact", data={**GOOD, "name": "<script>alert(1)</script>", "email": "x"})
    assert "<script>" not in r.text
    assert "&lt;script&gt;" in r.text
