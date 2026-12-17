from pathlib import Path
from flask import Flask, abort, request, render_template_string

app = Flask(__name__)
FOLDER = Path("files").resolve()   # an absolute path, so comparisons are reliable
FOLDER.mkdir(exist_ok=True)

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
{% if saved %}<p><strong>Saved.</strong></p>{% endif %}
<form action="{{ url_for('save') }}" method="post">
  <input type="hidden" name="filename" value="{{ filename }}">
  <textarea name="text" rows="20" cols="80">{{ text }}</textarea>
  <p><button>Save</button> <a href="{{ url_for('index') }}">Open another file</a></p>
</form>
"""

def safe_path(filename):
    """Return the full path for filename, or stop with an error page
    if the name is empty, a folder, or points outside FOLDER."""
    path = (FOLDER / filename).resolve()        # works out any ../ parts
    if not filename.strip() or not str(path).startswith(str(FOLDER)) or path == FOLDER:
        abort(400, "That file name is not allowed.")
    if path.is_dir():
        abort(400, "That is a folder, not a file.")
    return path

@app.route("/")
def index():
    return render_template_string(INDEX)

@app.route("/edit", methods=["POST"])
def edit():
    filename = request.form["filename"]
    path = safe_path(filename)
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    return render_template_string(EDIT, filename=filename, text=text, saved=False)

@app.route("/save", methods=["POST"])
def save():
    filename = request.form["filename"]
    path = safe_path(filename)     # check again: the hidden field can be changed too
    text = request.form["text"].replace("\r\n", "\n")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return render_template_string(EDIT, filename=filename, text=text, saved=True)

if __name__ == "__main__":
    app.run(debug=True)
