import contextlib, io, re
import pytest
from pathlib import Path

Path("teashop.py").write_text('''
from flask import Flask, request, render_template_string
app = Flask(__name__)
ORDERS = []
PAGE = """<!doctype html><title>Tea shop</title><h1>Order tea</h1>
<form method="post"><label>Tea <select name="tea"><option>Sencha</option><option>Assam</option></select></label>
<label>Cups <input name="cups" type="number"></label><button>Order</button></form>
{% if msg %}<p role="status">{{ msg }}</p>{% endif %}"""
@app.route("/", methods=["GET", "POST"])
def home():
    msg = None
    if request.method == "POST":
        ORDERS.append(request.form["tea"])
        msg = f"{request.form['cups']} cups of {request.form['tea']} ordered."
    return render_template_string(PAGE, msg=msg)
''')
Path("conftest.py").write_text('''
import threading, pytest
from werkzeug.serving import make_server
from teashop import app

@pytest.fixture(scope="session")
def live_server():
    server = make_server("127.0.0.1", 0, app)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.port}"
    server.shutdown()
''')
Path("test_order.py").write_text('''
from playwright.sync_api import Page, expect

def test_page_loads(page: Page, live_server):
    page.goto(live_server)
    expect(page).to_have_title("Tea shop")
    expect(page.get_by_role("heading", name="Order tea")).to_be_visible()

def test_can_order(page: Page, live_server):
    page.goto(live_server)
    page.get_by_label("Tea").select_option("Assam")
    page.get_by_label("Cups").fill("2")
    page.get_by_role("button", name="Order").click()
    expect(page.get_by_role("status")).to_have_text("2 cups of Assam ordered.")
''')
out = io.StringIO()
with contextlib.redirect_stdout(out):
    code = pytest.main(["-v", "-p", "no:cacheprovider", "test_order.py"])
for line in out.getvalue().splitlines():
    if "PASSED" in line or "FAILED" in line:
        print(re.sub(r"\s+\[\s*\d+%\]", "", line).replace("test_order.py::", ""))
print("exit code:", code)