import shutil
from datetime import datetime
from functools import wraps
from pathlib import Path
from flask import Flask, request, session, abort
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "change-me"                       # in real use: os.environ["EDITOR_SECRET"]
PASSWORD_HASH = generate_password_hash("open sesame")
NOTE, BACKUPS = Path("note.txt"), Path("backups")
NOTE.write_text("version 1\n")

def login_required(view):
    @wraps(view)
    def wrapper(*args, **kwargs):
        if "user" not in session:
            abort(401)
        return view(*args, **kwargs)
    return wrapper

@app.route("/login", methods=["POST"])
def login():
    if not check_password_hash(PASSWORD_HASH, request.form["password"]):
        abort(401)
    session["user"] = "editor"
    return "logged in"

@app.route("/save", methods=["POST"])
@login_required
def save():
    BACKUPS.mkdir(exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    shutil.copy2(NOTE, BACKUPS / f"note-{stamp}.txt")
    NOTE.write_text(request.form["text"])
    return "saved"

c = app.test_client()
print(c.post("/save", data={"text": "hacked"}).status_code, "before logging in")
print(c.post("/login", data={"password": "wrong"}).status_code, "with the wrong password")
print(c.post("/login", data={"password": "open sesame"}).text)
print(c.post("/save", data={"text": "version 2\n"}).text)
print(c.post("/save", data={"text": "version 3\n"}).text)
print(repr(NOTE.read_text()), "| backups:", sorted(p.read_text().strip() for p in BACKUPS.iterdir()))