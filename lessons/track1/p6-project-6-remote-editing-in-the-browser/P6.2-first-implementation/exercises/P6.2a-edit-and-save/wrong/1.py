from pathlib import Path
from flask import Flask, request, render_template_string

app = Flask(__name__)
FOLDER = Path("files")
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
<form action="{{ url_for('save_file') }}" method="post">
  <input type="hidden" name="filename" value="{{ filename }}">
  <textarea name="text" rows="20" cols="80">{{ text }}</textarea>
  <p><button>Save</button> <a href="{{ url_for('index') }}">Open another file</a></p>
</form>
"""

@app.route("/")
def index():
    return render_template_string(INDEX)

@app.route("/edit", methods=["POST"])
def edit():
    filename = request.form["filename"]
    path = FOLDER / filename
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    return render_template_string(EDIT, filename=filename, text=text, saved=False)

@app.route("/save_file", methods=["POST"])
def save_file():
    filename = request.form["filename"]   # sent back by the hidden field
    # Browsers send line breaks as \r\n; store plain \n instead.
    text = request.form["text"].replace("\r\n", "\n")
    (FOLDER / filename).write_text(text, encoding="utf-8")
    return render_template_string(EDIT, filename=filename, text=text, saved=True)

if __name__ == "__main__":
    app.run(debug=True)
