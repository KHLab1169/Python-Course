from pathlib import Path
from flask import Flask, request, render_template_string, redirect, url_for, abort

BASE = Path("files")
BASE.mkdir(exist_ok=True)
(BASE / "notes.txt").write_text("buy tea\n")

app = Flask(__name__)

def safe_path(name):
    path = (BASE / name).resolve()
    if not path.is_relative_to(BASE.resolve()):
        abort(403)
    return path

@app.route("/edit")
def edit():
    name = request.args["file"]
    path = safe_path(name)
    text = path.read_text() if path.exists() else ""
    return render_template_string("""<form action="/save" method="post">
<input type="hidden" name="file" value="{{ name }}"><textarea name="text">{{ text }}</textarea>
<button>Save</button></form>""", name=name, text=text)

@app.route("/save", methods=["POST"])
def save():
    name = request.form["file"]
    safe_path(name).write_text(request.form["text"])
    return redirect(url_for("edit", file=name))

c = app.test_client()
print(c.get("/edit?file=notes.txt").text)
r = c.post("/save", data={"file": "notes.txt", "text": "buy tea\nbuy scones\n"})
print(r.status_code, "redirect to", r.headers["Location"])
print(repr((BASE / "notes.txt").read_text()))
print(c.get("/edit?file=../../etc/passwd").status_code, "for a path outside the folder")