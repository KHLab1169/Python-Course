import sqlite3
from flask import Flask, abort, redirect, render_template_string, request, url_for

app = Flask(__name__)
app.config["DATABASE"] = "board.db"

SCHEMA = """CREATE TABLE IF NOT EXISTS messages (
    id       INTEGER PRIMARY KEY AUTOINCREMENT,
    subject  TEXT NOT NULL,
    sender   TEXT NOT NULL,
    text     TEXT NOT NULL,
    reply_to INTEGER REFERENCES messages(id),
    created  TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
)"""

def get_db():
    conn = sqlite3.connect(app.config["DATABASE"])
    conn.row_factory = sqlite3.Row
    conn.execute(SCHEMA)                 # makes the table the first time
    return conn

def build_threads(rows):
    messages = {row["id"]: dict(row, replies=[]) for row in rows}
    threads = []
    for msg in messages.values():
        parent = messages.get(msg["reply_to"])
        if parent:
            parent["replies"].append(msg)
        else:
            threads.append(msg)
    return threads

INDEX = """<!doctype html>
<title>Bulletin board</title>
<h1>Bulletin board</h1>
<p><a href="{{ url_for('new_message') }}">Start a new thread</a></p>
<ul>
{%- for msg in threads recursive %}
  <li><a href="{{ url_for('view', message_id=msg.id) }}">{{ msg.subject }}</a> by {{ msg.sender }}
  {%- if msg.replies %}<ul>{{ loop(msg.replies) }}</ul>{% endif %}</li>
{%- endfor %}
</ul>
"""

VIEW = """<!doctype html>
<title>{{ msg.subject }}</title>
<h1>{{ msg.subject }}</h1>
<p>From {{ msg.sender }} on {{ msg.created }}</p>
{% if msg.reply_to %}<p>In reply to <a href="{{ url_for('view', message_id=msg.reply_to) }}">message {{ msg.reply_to }}</a></p>{% endif %}
<pre style="white-space: pre-wrap">{{ msg.text }}</pre>
<p><a href="{{ url_for('new_message', reply_to=msg.id) }}">Reply</a> |
   <a href="{{ url_for('index') }}">Back to the board</a></p>
"""

POST = """<!doctype html>
<title>Post a message</title>
<h1>{{ 'Reply to ' + parent.subject if parent else 'New thread' }}</h1>
{% if error %}<p><strong>{{ error }}</strong></p>{% endif %}
<form method="new_message">
  <input type="hidden" name="reply_to" value="{{ parent.id if parent else '' }}">
  <p><label>Subject <input name="subject" value="{{ subject }}"></label></p>
  <p><label>Your name <input name="sender" value="{{ sender }}"></label></p>
  <p><textarea name="text" rows="8" cols="60">{{ text }}</textarea></p>
  <p><button>Post</button></p>
</form>
"""

@app.route("/")
def index():
    with get_db() as conn:
        rows = conn.execute("SELECT * FROM messages ORDER BY id").fetchall()
    return render_template_string(INDEX, threads=build_threads(rows))

@app.route("/message/<int:message_id>")
def view(message_id):
    with get_db() as conn:
        msg = conn.execute("SELECT * FROM messages WHERE id = ?", (message_id,)).fetchone()
    if msg is None:
        abort(404)
    return render_template_string(VIEW, msg=msg)

@app.route("/new_message", methods=["GET", "POST"])
def new_message():
    # The parent comes from ?reply_to=3 on the first visit, then from the hidden field.
    reply_to = request.values.get("reply_to", type=int)
    parent = None
    if reply_to is not None:
        with get_db() as conn:
            parent = conn.execute("SELECT * FROM messages WHERE id = ?", (reply_to,)).fetchone()
        if parent is None:
            abort(404)

    if request.method == "GET":
        subject = "Re: " + parent["subject"] if parent else ""
        return render_template_string(POST, parent=parent, subject=subject, sender="", text="", error="")

    subject = request.form["subject"].strip()
    sender = request.form["sender"].strip()
    text = request.form["text"].strip()
    if not (subject and sender and text):
        page = render_template_string(POST, parent=parent, subject=subject, sender=sender,
                                      text=text, error="Please fill in every field.")
        return page, 400

    with get_db() as conn:              # "with" commits for us when it ends without errors
        cur = conn.execute(
            "INSERT INTO messages (subject, sender, text, reply_to) VALUES (?, ?, ?, ?)",
            (subject, sender, text, reply_to))
    return redirect(url_for("view", message_id=cur.lastrowid))

if __name__ == "__main__":
    app.run()
