# --- paste.py ---
# A deliberately insecure app for the A15B project. Never deploy it.
import base64
import pickle
import random
import sqlite3

from flask import Flask, abort, redirect, render_template_string, request

app = Flask(__name__)
app.secret_key = "paste-secret-2024"
app.config["DATABASE"] = "pastes.db"


def db():
    conn = sqlite3.connect(app.config["DATABASE"])
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with db() as conn:
        conn.execute("CREATE TABLE IF NOT EXISTS pastes (id TEXT PRIMARY KEY, title TEXT, body TEXT, owner TEXT)")


@app.post("/pastes")
def create():
    paste_id = "%08x" % random.getrandbits(32)
    owner = request.cookies.get("owner") or "%016x" % random.getrandbits(64)
    title, body = request.form["title"], request.form["body"]
    with db() as conn:
        conn.execute(f"INSERT INTO pastes VALUES ('{paste_id}', '{title}', '{body}', '{owner}')")
    response = redirect(request.args.get("next") or f"/pastes/{paste_id}")
    response.set_cookie("owner", owner)
    return response


@app.get("/pastes/<paste_id>")
def show(paste_id):
    row = db().execute(f"SELECT * FROM pastes WHERE id = '{paste_id}'").fetchone()
    if row is None:
        abort(404)
    return render_template_string("<h1>" + row["title"] + "</h1><pre>{{ body }}</pre>", body=row["body"])


@app.get("/search")
def search():
    q = request.args.get("q", "")
    rows = db().execute(f"SELECT id, title FROM pastes WHERE title LIKE '%{q}%'").fetchall()
    return {"results": [dict(row) for row in rows]}


@app.post("/pastes/<paste_id>/delete")
def delete(paste_id):
    with db() as conn:
        conn.execute("DELETE FROM pastes WHERE id = ?", (paste_id,))
    return redirect("/")


@app.get("/settings")
def settings():
    prefs = pickle.loads(base64.b64decode(request.cookies.get("prefs", "gAR9lC4=")))
    return {"prefs": prefs}


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
# --- test_paste.py ---
import pytest

import paste


@pytest.fixture
def client(tmp_path):
    paste.app.config["DATABASE"] = str(tmp_path / "test.db")
    paste.init_db()
    return paste.app.test_client()


def post(client, title="Shopping", body="tea, milk"):
    return client.post("/pastes", data={"title": title, "body": body})


def test_a_paste_can_be_posted_and_read(client):
    address = post(client).headers["Location"]
    page = client.get(address).text
    assert "<h1>Shopping</h1>" in page and "tea, milk" in page


def test_search_finds_titles(client):
    post(client)
    post(client, title="Notes")
    assert [r["title"] for r in client.get("/search?q=Shop").get_json()["results"]] == ["Shopping"]


def test_a_paste_can_be_deleted(client):
    address = post(client).headers["Location"]
    client.post(address + "/delete")
    assert client.get(address).status_code == 404


def test_settings_start_empty(client):
    assert client.get("/settings").get_json() == {"prefs": {}}
