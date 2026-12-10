import sqlite3
from flask import Flask, abort, redirect, render_template_string, request, url_for

app = Flask(__name__)
app.config["DATABASE"] = "board.db"
PER_PAGE = 10

SCHEMA = """CREATE TABLE IF NOT EXISTS messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT, subject TEXT NOT NULL, sender TEXT NOT NULL,
    text TEXT NOT NULL, reply_to INTEGER REFERENCES messages(id),
    created TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP)"""

def get_db():
    conn = sqlite3.connect(app.config["DATABASE"])
    conn.row_factory = sqlite3.Row
    conn.execute(SCHEMA)
    return conn

def attach_replies(threads, rows):
    """Give each thread (and each reply) a nested 'replies' list."""
    messages = {row["id"]: dict(row, replies=[]) for row in rows}
    top = [dict(t, replies=[]) for t in threads]
    messages.update({t["id"]: t for t in top})
    for msg in messages.values():
        parent = messages.get(msg["reply_to"])
        if parent:
            parent["replies"].append(msg)
    return top

INDEX = """<!doctype html>
<title>Bulletin board</title>
<h1>Bulletin board</h1>
<form><input name="q" value="{{ q }}" placeholder="Search"> <button>Search</button>
{% if q %}<a href="{{ url_for('index') }}">Clear</a>{% endif %}</form>
<p><a href="{{ url_for('post') }}">Start a new thread</a></p>
{% if q %}<p>{{ total }} message(s) match "{{ q }}".</p>{% endif %}
<ul>
{%- for msg in threads recursive %}
  <li><a href="{{ url_for('view', message_id=msg.id) }}">{{ msg.subject }}</a> by {{ msg.sender }}
  {%- if msg.replies %}<ul>{{ loop(msg.replies) }}</ul>{% endif %}</li>
{%- endfor %}
</ul>
<p>Page {{ page }} of {{ pages }}
{% if page > 1 %}<a href="{{ url_for('index', q=q or None, page=page - 1) }}">Newer</a>{% endif %}
{% if page < pages %}<a href="{{ url_for('index', q=q or None, page=page + 1) }}">Older</a>{% endif %}</p>
"""

@app.route("/")
def index():
    q = request.args.get("q", "").strip()
    page = max(request.args.get("page", 1, type=int), 1)
    offset = (page - 1) * PER_PAGE
    with get_db() as conn:
        if q:
            # Search every message, newest first, and show matches as a flat list.
            pattern = f"%{q}%"
            where = "WHERE subject LIKE ? OR text LIKE ? OR sender LIKE ?"
            total = conn.execute(f"SELECT COUNT(*) FROM messages {where}",
                                 (pattern, pattern, pattern)).fetchone()[0]
            rows = conn.execute(f"SELECT * FROM messages {where} ORDER BY id DESC LIMIT ? OFFSET ?",
                                (pattern, pattern, pattern, PER_PAGE, offset)).fetchall()
            threads = [dict(row, replies=[]) for row in rows]
        else:
            # Page through thread starters, then attach all their replies.
            total = conn.execute("SELECT COUNT(*) FROM messages WHERE reply_to IS NULL").fetchone()[0]
            starters = conn.execute(
                "SELECT * FROM messages WHERE reply_to IS NULL ORDER BY id DESC LIMIT ? OFFSET ?",
                (PER_PAGE, offset)).fetchall()
            replies = conn.execute("SELECT * FROM messages WHERE reply_to IS NOT NULL ORDER BY id").fetchall()
            threads = attach_replies(starters, replies)
    pages = max((total + PER_PAGE - 1) // PER_PAGE, 1)   # round up
    return render_template_string(INDEX, threads=threads, q=q, page=page, pages=pages, total=total)

VIEW = """<!doctype html>
<title>{{ msg.subject }}</title>
<h1>{{ msg.subject }}</h1>
<p>From {{ msg.sender }} on {{ msg.created }}</p>
{% if msg.reply_to %}<p>In reply to <a href="{{ url_for('view', message_id=msg.reply_to) }}">message {{ msg.reply_to }}</a></p>{% endif %}
<pre style="white-space: pre-wrap">{{ msg.text }}</pre>
<p><a href="{{ url_for('post', reply_to=msg.id) }}">Reply</a> | <a href="{{ url_for('index') }}">Back to the board</a></p>
"""

@app.route("/message/<int:message_id>")
def view(message_id):
    with get_db() as conn:
        msg = conn.execute("SELECT * FROM messages WHERE id = ?", (message_id,)).fetchone()
    if msg is None:
        abort(404)
    return render_template_string(VIEW, msg=msg)

POST = """<!doctype html>
<title>Post a message</title>
<h1>{{ 'Reply to ' + parent.subject if parent else 'New thread' }}</h1>
{% if error %}<p><strong>{{ error }}</strong></p>{% endif %}
<form method="post">
  <input type="hidden" name="reply_to" value="{{ parent.id if parent else '' }}">
  <p><label>Subject <input name="subject" value="{{ subject }}"></label></p>
  <p><label>Your name <input name="sender" value="{{ sender }}"></label></p>
  <p><textarea name="text" rows="8" cols="60">{{ text }}</textarea></p>
  <p><button>Post</button></p>
</form>
"""

@app.route("/post", methods=["GET", "POST"])
def post():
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
    subject, sender, text = (request.form[k].strip() for k in ("subject", "sender", "text"))
    if not (subject and sender and text):
        return render_template_string(POST, parent=parent, subject=subject, sender=sender,
                                      text=text, error="Please fill in every field."), 400
    with get_db() as conn:
        cur = conn.execute("INSERT INTO messages (subject, sender, text, reply_to) VALUES (?, ?, ?, ?)",
                           (subject, sender, text, reply_to))
    return redirect(url_for("view", message_id=cur.lastrowid))

if __name__ == "__main__":
    app.run(debug=True)
