import contextlib, io, re
import pytest
from pathlib import Path

Path("tasks_app.py").write_text('''
from flask import Flask, jsonify, request, render_template_string
app = Flask(__name__)
TASKS = []
@app.post("/api/tasks")
def add():
    data = request.get_json(silent=True) or {}
    title = str(data.get("title", "")).strip()
    if not title:
        return jsonify(error="title is required"), 400
    if any(t["title"].lower() == title.lower() for t in TASKS):
        return jsonify(error=f"{title!r} already exists"), 409
    TASKS.append({"id": len(TASKS) + 1, "title": title})
    return jsonify(TASKS[-1]), 201
@app.get("/api/tasks/<int:tid>")
def one(tid):
    match = [t for t in TASKS if t["id"] == tid]
    return (jsonify(match[0]), 200) if match else (jsonify(error="not found"), 404)
@app.get("/")
def page():
    return render_template_string("<h1>Tasks</h1><ul>{% for t in tasks %}<li>{{ t.title }}</li>{% endfor %}</ul>", tasks=TASKS)
''')
Path("conftest.py").write_text('''
import threading, pytest
from werkzeug.serving import make_server
import tasks_app

@pytest.fixture(scope="session")
def live_server():
    server = make_server("127.0.0.1", 0, tasks_app.app)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.port}"
    server.shutdown()

@pytest.fixture(autouse=True)
def reset():
    tasks_app.TASKS.clear()

@pytest.fixture
def api(playwright, live_server):
    ctx = playwright.request.new_context(base_url=live_server)
    yield ctx
    ctx.dispose()
''')
Path("test_tasks_api.py").write_text('''
import pytest
from playwright.sync_api import expect

def test_create_returns_201_and_the_task(api):
    r = api.post("/api/tasks", data={"title": "buy tea"})
    assert r.status == 201
    assert r.json() == {"id": 1, "title": "buy tea"}

@pytest.mark.parametrize("body, status, error", [
    ({}, 400, "title is required"),
    ({"title": "   "}, 400, "title is required"),
])
def test_validation_errors(api, body, status, error):
    r = api.post("/api/tasks", data=body)
    assert (r.status, r.json()["error"]) == (status, error)

def test_duplicate_is_a_conflict(api):
    api.post("/api/tasks", data={"title": "Buy tea"})
    r = api.post("/api/tasks", data={"title": "buy TEA"})
    assert r.status == 409

def test_unknown_id_is_404(api):
    assert api.get("/api/tasks/42").status == 404

def test_seeded_tasks_appear_on_the_page(api, page, live_server):
    for title in ["first", "second"]:
        expect(api.post("/api/tasks", data={"title": title})).to_be_ok()
    page.goto(live_server)
    expect(page.get_by_role("listitem")).to_have_text(["first", "second"])
''')
out = io.StringIO()
with contextlib.redirect_stdout(out):
    pytest.main(["-v", "-p", "no:cacheprovider", "test_tasks_api.py"])
for line in out.getvalue().splitlines():
    if "PASSED" in line or "FAILED" in line:
        print(re.sub(r"\s+\[\s*\d+%\]", "", line).replace("test_tasks_api.py::", ""))