from pathlib import Path
from flask import Flask, request, render_template_string

app = Flask(__name__)
FOLDER = Path("files")


@app.route("/edit", methods=["POST"])
def edit():
    filename = request.form["filename"]
    return "Not written yet"


if __name__ == "__main__":
    app.run(debug=True)
