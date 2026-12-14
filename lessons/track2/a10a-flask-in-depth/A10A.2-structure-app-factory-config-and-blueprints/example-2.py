# pip install flask, then run: python example-2.py
# The one-file app that exercise A10A.2a splits into a package.
from flask import Flask, redirect, render_template_string, request, url_for

app = Flask(__name__)
app.secret_key = "dev-only-change-me"
BOOKMARKS = []  # shared by everything that imports this module

PAGE = """<h1>Bookmarks</h1>
<form method="post" action="{{ url_for('add') }}">
  <input name="title"> <input name="url"> <button>Add</button>
</form>
<ul>{% for b in bookmarks %}<li><a href="{{ b.url }}">{{ b.title }}</a></li>{% endfor %}</ul>"""


def valid(title, url):
    return bool(title) and url.startswith(("http://", "https://"))


@app.get("/")
def index():
    return render_template_string(PAGE, bookmarks=BOOKMARKS)


@app.post("/add")
def add():
    title, url = request.form.get("title", "").strip(), request.form.get("url", "").strip()
    if not valid(title, url):
        return "A title and an http(s) address are required.", 400
    BOOKMARKS.append({"title": title, "url": url})
    return redirect(url_for("index"))


@app.get("/api/bookmarks")
def api_list():
    return {"bookmarks": BOOKMARKS}


if __name__ == "__main__":
    client = app.test_client()
    print(client.post("/add", data={"title": "Flask", "url": "https://flask.palletsprojects.com"}).status_code)
    print(client.post("/add", data={"title": "Bad", "url": "javascript:alert(1)"}).status_code)
    print(client.get("/api/bookmarks").get_json())
