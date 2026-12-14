# Run this on your own computer, in a fresh folder:
#   python -m venv .venv  and activate it
#   pip install flask pytest selenium
#   and have Google Chrome installed
# Then save the three files below and run:  pytest

# --- guestbook.py ---
# guestbook.py: the small app every lesson in this module tests.
from flask import Flask, jsonify, render_template_string, request

app = Flask(__name__)
ENTRIES = []          # kept in memory; tests reset it before each test

PAGE = """<!doctype html>
<title>Guestbook</title>
<h1>Guestbook</h1>
<form method="post">
  <label>Name <input name="name"></label>
  <label>Message <textarea name="message"></textarea></label>
  <button>Sign</button>
</form>
{% if error %}<p role="alert">{{ error }}</p>{% endif %}
<h2>Signed so far</h2>
<p data-testid="count">{{ entries|length }} entries</p>
<ul aria-label="Entries">
{% for e in entries %}<li><b>{{ e.name }}</b>: {{ e.message }}</li>{% endfor %}
</ul>"""


def check(name, message):
    """Return an error message, or None when the entry is valid."""
    if not name.strip() or not message.strip():
        return "Name and message are both required."
    if len(message) > 200:
        return "Messages are limited to 200 characters."
    return None


@app.route("/", methods=["GET", "POST"])
def home():
    error = None
    if request.method == "POST":
        name, message = request.form["name"], request.form["message"]
        error = check(name, message)
        if error is None:
            ENTRIES.append({"name": name.strip(), "message": message.strip()})
    return render_template_string(PAGE, entries=ENTRIES, error=error)


@app.get("/api/entries")
def list_entries():
    return jsonify(ENTRIES)


@app.post("/api/entries")
def add_entry():
    data = request.get_json(silent=True) or {}
    name, message = str(data.get("name", "")), str(data.get("message", ""))
    error = check(name, message)
    if error:
        return jsonify(error=error), 400
    entry = {"name": name.strip(), "message": message.strip()}
    ENTRIES.append(entry)
    return jsonify(entry), 201


@app.delete("/api/entries")
def clear_entries():          # a test-only reset; a real app would protect this
    ENTRIES.clear()
    return "", 204


if __name__ == "__main__":
    app.run(debug=True)


# --- conftest.py ---
# conftest.py: start the guestbook on a free port once per session, and a fresh browser per test.
import logging
import os
import threading

import pytest
from selenium import webdriver
from werkzeug.serving import make_server

import guestbook

logging.getLogger("werkzeug").setLevel(logging.WARNING)   # keep request logs out of failure reports


@pytest.fixture(scope="session")
def base_url():
    server = make_server("127.0.0.1", 0, guestbook.app)    # port 0 = any free port
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield f"http://127.0.0.1:{server.server_port}"
    server.shutdown()


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    if not os.environ.get("HEADED"):
        options.add_argument("--headless=new")
    browser = webdriver.Chrome(options=options)   # Selenium Manager finds the matching driver
    yield browser
    browser.quit()                                # even when the test failed


@pytest.fixture(autouse=True)
def empty_guestbook():
    guestbook.ENTRIES.clear()     # every test starts from an empty guestbook

# --- test_home.py ---
# test_home.py -- run with: pytest  (or HEADED=1 pytest to watch)
from selenium.webdriver.common.by import By


def test_home_page_has_title(driver, base_url):
    driver.get(base_url + "/")
    assert driver.title == "Guestbook"


def test_new_guestbook_is_empty(driver, base_url):
    driver.get(base_url + "/")
    assert driver.find_element(By.CSS_SELECTOR, "[data-testid=count]").text == "0 entries"
