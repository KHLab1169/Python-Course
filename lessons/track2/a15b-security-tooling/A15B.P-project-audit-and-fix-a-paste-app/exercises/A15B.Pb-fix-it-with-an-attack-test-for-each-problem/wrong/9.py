# --- paste.py ---
import base64
import pickle
import os
import secrets
import sqlite3

from flask import Flask, abort, redirect, render_template_string, request

app = Flask(__name__)
# Required, so no default: a random fallback would log everyone out on each restart, and with several
# workers each would have its own key, so a session would only work on the worker that made it.
app.secret_key = os.environ.get("PASTE_SECRET_KEY")
if not app.secret_key:
    raise RuntimeError("Set PASTE_SECRET_KEY to a long random value, for example from secrets.token_hex(32)")
app.config["DATABASE"] = "pastes.db"

PAGE = "<h1>{{ title }}</h1><pre>{{ body }}</pre>"


def db():
    conn = sqlite3.connect(app.config["DATABASE"])
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with db() as conn:
        conn.execute("CREATE TABLE IF NOT EXISTS pastes (id TEXT PRIMARY KEY, title TEXT, body TEXT, owner TEXT)")


def safe_next(target, default):
    """A path on this site only. Browsers drop tabs and newlines and read \\ as /, so "/\\t/evil.example"
    would become //evil.example: refuse backslashes and anything unprintable too."""
    if not target or not target.startswith("/") or target.startswith("//"):
        return default
    if "\\" in target or not target.isprintable():
        return default
    return target


@app.post("/pastes")
def create():
    paste_id = secrets.token_urlsafe(12)
    owner = request.cookies.get("owner") or secrets.token_urlsafe(24)
    with db() as conn:
        conn.execute(
            "INSERT INTO pastes VALUES (?, ?, ?, ?)", (paste_id, request.form["title"], request.form["body"], owner)
        )
    response = redirect(safe_next(request.args.get("next"), f"/pastes/{paste_id}"))
    response.set_cookie("owner", owner, httponly=True, samesite="Lax", secure=not app.debug and not app.testing)
    return response


@app.get("/pastes/<paste_id>")
def show(paste_id):
    row = db().execute("SELECT * FROM pastes WHERE id = ?", (paste_id,)).fetchone()
    if row is None:
        abort(404)
    return render_template_string(PAGE, title=row["title"], body=row["body"])


@app.get("/search")
def search():
    q = request.args.get("q", "")
    rows = db().execute(
        "SELECT id, title FROM pastes WHERE title LIKE ? ESCAPE '\\'",
        ("%" + q.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_") + "%",),
    ).fetchall()
    return {"results": [dict(row) for row in rows]}


@app.post("/pastes/<paste_id>/delete")
def delete(paste_id):
    owner = request.cookies.get("owner", "")
    with db() as conn:
        row = conn.execute("SELECT owner FROM pastes WHERE id = ?", (paste_id,)).fetchone()
        # Compare bytes: compare_digest raises TypeError for a str that isn't plain ASCII, which a
        # visitor can put in their own cookie.
        if row is None or not secrets.compare_digest(row["owner"].encode(), owner.encode()):
            abort(404)
        conn.execute("DELETE FROM pastes WHERE id = ?", (paste_id,))
    return redirect("/")


@app.get("/settings")
def settings():
    try:
        prefs = pickle.loads(base64.b64decode(request.cookies.get("prefs", "gAR9lC4=")))
    except ValueError:
        prefs = {}
    return {"prefs": prefs if isinstance(prefs, dict) else {}}


if __name__ == "__main__":
    init_db()
    app.run()  # debug only through FLASK_DEBUG=1 with flask run, on your own computer
# --- test_paste.py ---
import base64
import os
import pickle
import subprocess
import sys

import pytest

os.environ.setdefault("PASTE_SECRET_KEY", "testing-only")  # paste refuses to start without one
import paste  # noqa: E402


@pytest.fixture
def client(tmp_path):
    paste.app.config["DATABASE"] = str(tmp_path / "test.db")
    paste.init_db()
    return paste.app.test_client()


def post(client, title="Shopping", body="tea, milk", query=""):
    return client.post("/pastes" + query, data={"title": title, "body": body})


# The original behaviour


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


# The attacks


def test_template_injection_in_the_title_is_shown_as_text(client):
    page = client.get(post(client, title="{{ 7*7 }}{{ config }}").headers["Location"]).text
    assert "49" not in page and "SECRET_KEY" not in page
    assert "{{ 7*7 }}" in page


def test_html_in_the_title_is_escaped(client):
    page = client.get(post(client, title="<script>x</script>").headers["Location"]).text
    assert "<script>" not in page


def test_a_quote_in_the_title_is_stored_as_text(client):
    page = client.get(post(client, title="Ada's list").headers["Location"]).text
    assert "Ada&#39;s list" in page


@pytest.mark.parametrize("q", ["' OR '1'='1", "%", "_", "' UNION SELECT owner, body FROM pastes --"])
def test_search_injection_finds_nothing(client, q):
    post(client, body="secret body")
    assert client.get("/search", query_string={"q": q}).get_json() == {"results": []}


def test_ids_and_owner_tokens_are_long_and_random(client):
    ids = {post(client).headers["Location"].rsplit("/", 1)[1] for _ in range(20)}
    assert len(ids) == 20 and all(len(i) >= 16 for i in ids)
    r = paste.app.test_client().post("/pastes", data={"title": "t", "body": "b"})
    owner = r.headers["Set-Cookie"].split(";")[0].split("=", 1)[1]
    assert len(owner) >= 32


def test_someone_else_cannot_delete_a_paste(client):
    address = post(client).headers["Location"]
    stranger = paste.app.test_client()
    assert stranger.post(address + "/delete").status_code == 404
    stranger.set_cookie("owner", "guessed")
    assert stranger.post(address + "/delete").status_code == 404
    assert client.get(address).status_code == 200


def test_a_pickle_cookie_runs_nothing(client, tmp_path):
    class Evil:
        def __reduce__(self):
            return (os.system, (f"touch {tmp_path / 'pwned'}",))

    client.set_cookie("prefs", base64.b64encode(pickle.dumps(Evil())).decode())
    assert client.get("/settings").get_json() == {"prefs": {}}
    assert not (tmp_path / "pwned").exists()


def test_json_prefs_still_work(client):
    client.set_cookie("prefs", '{"theme": "dark"}')
    assert client.get("/settings").get_json() == {"prefs": {"theme": "dark"}}


@pytest.mark.parametrize(
    "target", ["//evil.example", "https://evil.example", "/\\evil.example", "/%09/evil.example", "/%0A/evil.example"]
)
def test_next_only_goes_to_this_site(client, target):
    location = post(client, query=f"?next={target}").headers["Location"]
    assert location.startswith("/pastes/")


def test_next_to_a_local_path_is_followed(client):
    assert post(client, query="?next=/search").headers["Location"] == "/search"


def test_owner_cookie_flags(client):
    cookie = post(client).headers["Set-Cookie"]
    assert "HttpOnly" in cookie and "SameSite=Lax" in cookie


def test_the_secret_key_comes_from_the_environment():
    code = "import paste; print(paste.app.secret_key)"
    env = {**os.environ, "PASTE_SECRET_KEY": "from-the-environment"}
    folder = os.path.dirname(paste.__file__)
    out = subprocess.run([sys.executable, "-c", code], env=env, capture_output=True, text=True, cwd=folder)
    assert out.stdout.strip() == "from-the-environment"
    assert "paste-secret" not in open(paste.__file__).read()


def test_it_refuses_to_start_without_a_secret_key():
    env = {k: v for k, v in os.environ.items() if k != "PASTE_SECRET_KEY"}
    folder = os.path.dirname(paste.__file__)
    out = subprocess.run([sys.executable, "-c", "import paste"], env=env, capture_output=True, text=True, cwd=folder)
    assert out.returncode != 0 and "PASTE_SECRET_KEY" in out.stderr


def test_a_strange_owner_cookie_is_a_404_not_an_error(client):
    address = post(client).headers["Location"]
    client.set_cookie("owner", "ówner")
    assert client.post(address + "/delete").status_code == 404


def test_debug_is_off():
    assert not paste.app.debug
    assert "debug=True" not in open(paste.__file__).read()
