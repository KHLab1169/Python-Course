import os
import shutil
from datetime import datetime
from pathlib import Path
from flask import Flask, abort, request, render_template_string
from werkzeug.security import check_password_hash

PASSWORD_HASH = os.environ.get("EDITOR_PASSWORD_HASH")
if not PASSWORD_HASH:
    raise SystemExit("Set EDITOR_PASSWORD_HASH first. Run make_hash.py to create one.")

app = Flask(__name__)
FOLDER = Path("files").resolve()
BACKUPS = Path("backups").resolve()    # kept outside FOLDER so they cannot be edited
FOLDER.mkdir(exist_ok=True)
BACKUPS.mkdir(exist_ok=True)

INDEX = """<!doctype html>
<title>Remote editor</title>
<h1>Remote editor</h1>
<form action="{{ url_for('edit') }}" method="post">
  <label>File name: <input name="filename"></label>
  <button>Open</button>
</form>
"""

EDIT = """<!doctype html>
<title>Editing {{ filename }}</title>
<h1>Editing {{ filename }}</h1>
{% if message %}<p><strong>{{ message }}</strong></p>{% endif %}
<form action="{{ url_for('save') }}" method="post">
  <input type="hidden" name="filename" value="{{ filename }}">
  <textarea name="text" rows="20" cols="80">{{ text }}</textarea>
  <p><label>Password: <input type="password" name="password"></label>
     <button>Save</button> <a href="{{ url_for('index') }}">Open another file</a></p>
</form>
<h2>Backups</h2>
{% if backups %}
<ul>{% for b in backups %}<li>{{ b }}</li>{% endfor %}</ul>
{% else %}<p>No backups yet.</p>{% endif %}
"""

def safe_path(filename):
    path = (FOLDER / filename).resolve()
    if not filename.strip() or not path.is_relative_to(FOLDER) or path == FOLDER or path.is_dir():
        abort(400, "That file name is not allowed.")
    return path

def backup_prefix(path):
    """notes/today.txt becomes notes__today.txt, so backups never clash."""
    return "__".join(path.relative_to(FOLDER).parts)

def list_backups(path):
    names = [b.name for b in BACKUPS.glob(backup_prefix(path) + ".*.bak")]
    return sorted(names, reverse=True)       # newest first

def make_backup(path):
    if path.exists():
        stamp = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
        shutil.copy2(path, BACKUPS / f"{backup_prefix(path)}.{stamp}.bak")

def show_page(filename, path, text, message=""):
    return render_template_string(EDIT, filename=filename, text=text,
                                  message=message, backups=list_backups(path))

@app.route("/")
def index():
    return render_template_string(INDEX)

@app.route("/edit", methods=["POST"])
def edit():
    filename = request.form["filename"]
    path = safe_path(filename)
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    return show_page(filename, path, text)

@app.route("/save", methods=["POST"])
def save():
    filename = request.form["filename"]
    path = safe_path(filename)
    text = request.form["text"].replace("\r\n", "\n")
    if not check_password_hash(PASSWORD_HASH, request.form.get("password", "")):
        return show_page(filename, path, text, "Wrong password. Nothing was saved."), 403
    make_backup(path)                     # copy the old version first
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return show_page(filename, path, text, "Saved.")

if __name__ == "__main__":
    app.run()
