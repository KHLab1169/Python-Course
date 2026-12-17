import sqlite3
from flask import Flask, abort, render_template_string

app = Flask(__name__)
app.config["DATABASE"] = "board.db"      # made by setup_db.py

def get_db():
    conn = sqlite3.connect(app.config["DATABASE"])
    conn.row_factory = sqlite3.Row
    return conn

def build_threads(rows):
    """Turn a flat list of rows into nested dicts, each with a 'replies' list."""
    messages = {row["id"]: dict(row, replies=[]) for row in rows}
    threads = []
    for msg in messages.values():
        parent = messages.get(msg["reply_to"])
        if parent:
            parent["replies"].append(msg)
        else:
            threads.append(msg)          # no parent: it starts a thread
    return threads

INDEX = """<!doctype html>
<title>Bulletin board</title>
<h1>Bulletin board</h1>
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
<p><a href="{{ url_for('index') }}">Back to the board</a></p>
"""

@app.route("/")
def index():
    with get_db() as conn:
        rows = conn.execute("SELECT * FROM messages WHERE reply_to IS NULL").fetchall()
    return render_template_string(INDEX, threads=build_threads(rows))

@app.route("/message/<int:message_id>")
def view(message_id):
    with get_db() as conn:
        msg = conn.execute("SELECT * FROM messages WHERE id = ?", (message_id,)).fetchone()
    if msg is None:
        abort(404)
    return render_template_string(VIEW, msg=msg)

if __name__ == "__main__":
    app.run(debug=True)
