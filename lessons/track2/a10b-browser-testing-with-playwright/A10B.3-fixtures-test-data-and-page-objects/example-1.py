import contextlib, io, re
import pytest
from pathlib import Path

Path("todo_app.py").write_text('''
from flask import Flask, request, render_template_string, redirect
app = Flask(__name__)
TODOS = []
PAGE = """<title>Todos</title><h1>Todos</h1>
<form method="post"><label>New task <input name="task"></label><button>Add</button></form>
<p data-testid="count">{{ todos|length }} open</p>
<ul>{% for t in todos %}<li>{{ t }}</li>{% endfor %}</ul>"""
@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST" and request.form["task"].strip():
        TODOS.append(request.form["task"].strip())
        return redirect("/")
    return render_template_string(PAGE, todos=TODOS)
''')
Path("conftest.py").write_text('''
import threading, pytest
from werkzeug.serving import make_server
import todo_app

@pytest.fixture(scope="session")
def live_server():
    server = make_server("127.0.0.1", 0, todo_app.app)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.port}"
    server.shutdown()

@pytest.fixture(autouse=True)
def reset_data():
    todo_app.TODOS.clear()
''')
Path("todo_page.py").write_text('''
class TodoPage:
    def __init__(self, page, base_url):
        self.page, self.base_url = page, base_url
        self.task_input = page.get_by_label("New task")
        self.add_button = page.get_by_role("button", name="Add")
        self.items = page.get_by_role("listitem")
        self.count = page.get_by_test_id("count")

    def goto(self):
        self.page.goto(self.base_url)
        return self

    def add(self, *tasks):
        for task in tasks:
            self.task_input.fill(task)
            self.add_button.click()
        return self
''')
Path("test_todos.py").write_text('''
import pytest
from playwright.sync_api import expect
from todo_page import TodoPage
import todo_app

@pytest.fixture
def todos(page, live_server):
    return TodoPage(page, live_server).goto()

def test_starts_empty(todos):
    expect(todos.count).to_have_text("0 open")

def test_add_two_tasks(todos):
    todos.add("buy tea", "call Ben")
    expect(todos.items).to_have_text(["buy tea", "call Ben"])
    expect(todos.count).to_have_text("2 open")

def test_blank_task_is_ignored(todos):
    todos.add("   ")
    expect(todos.items).to_have_count(0)

def test_seeded_data_shows_up(todos):
    todo_app.TODOS.extend(["seeded 1", "seeded 2", "seeded 3"])
    todos.goto()
    expect(todos.count).to_have_text("3 open")
''')
out = io.StringIO()
with contextlib.redirect_stdout(out):
    pytest.main(["-v", "-p", "no:cacheprovider", "test_todos.py"])
for line in out.getvalue().splitlines():
    if "PASSED" in line or "FAILED" in line:
        print(re.sub(r"\s+\[\s*\d+%\]", "", line).replace("test_todos.py::", ""))