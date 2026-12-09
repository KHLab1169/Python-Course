# --- conftest.py ---
# conftest.py: start the guestbook on a free port once per test session.
import threading

import pytest
from werkzeug.serving import make_server

import guestbook


@pytest.fixture(scope="session")
def base_url():
    server = make_server("127.0.0.1", 0, guestbook.app)    # port 0 = any free port
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield f"http://127.0.0.1:{server.server_port}"
    server.shutdown()


@pytest.fixture(autouse=True)
def empty_guestbook():
    guestbook.ENTRIES.clear()     # every test starts from an empty guestbook


@pytest.fixture
def api(playwright, base_url):
    context = playwright.request.new_context(base_url=base_url)   # no browser needed
    yield context
    context.dispose()

# --- test_api.py ---
# test_api.py: the JSON API, tested without opening a browser.
def test_starts_empty(api):
    response = api.get("/api/entries")
    assert response.ok
    assert response.json() == []


def test_post_creates_an_entry(api):
    response = api.post("/api/entries", data={"name": "Ada", "message": "Hi"})
    assert response.status == 201
    assert response.json() == {"name": "Ada", "message": "Hi"}
    assert api.get("/api/entries").json() == [{"name": "Ada", "message": "Hi"}]


def test_spaces_are_trimmed(api):
    response = api.post("/api/entries", data={"name": "  Ada ", "message": " Hi  "})
    assert response.json() == {"name": "Ada", "message": "Hi"}


def test_missing_message_is_a_400(api):
    response = api.post("/api/entries", data={"name": "Ada"})
    assert response.status == 400
    assert "required" in response.json()["error"]
    assert api.get("/api/entries").json() == []       # and nothing was stored


def test_body_that_is_not_json_is_a_400(api):
    response = api.post("/api/entries", data="hello", headers={"Content-Type": "text/plain"})
    assert response.status == 400
