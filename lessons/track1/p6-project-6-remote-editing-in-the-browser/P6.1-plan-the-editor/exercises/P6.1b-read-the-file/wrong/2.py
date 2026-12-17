from pathlib import Path
from flask import Flask, request, render_template_string

app = Flask(__name__)
FOLDER = Path("files")        # the only folder the editor may use
FOLDER.mkdir(exist_ok=True)   # create it the first time

FORM = """<!doctype html>
<title>Remote editor</title>
<h1>Remote editor</h1>
<form action="/edit" method="post">
  <label>File name: <input name="filename"></label>
  <button>Open</button>
</form>
"""

# {{ name }} marks a place where a value is filled in.
EDIT = """<!doctype html>
<title>Editing {{ filename }}</title>
<h1>Editing {{ filename }}</h1>
<textarea name="text" rows="20" cols="80">{{ text|safe }}</textarea>
"""

@app.route("/")
def index():
    return FORM

@app.route("/edit", methods=["POST"])
def edit():
    filename = request.form["filename"]       # the field named "filename"
    path = FOLDER / filename
    if path.exists():
        text = path.read_text(encoding="utf-8")
    else:
        text = ""                             # a new, empty file
    return render_template_string(EDIT, filename=filename, text=text)

if __name__ == "__main__":
    app.run(debug=True)
