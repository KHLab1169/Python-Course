import sqlite3
from flask import Flask, request, redirect, url_for

app = Flask(__name__)
DB = "board.db"

def connect():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

with connect() as conn:
    conn.execute("DROP TABLE IF EXISTS messages")
    conn.execute("CREATE TABLE messages (id INTEGER PRIMARY KEY, subject TEXT, sender TEXT, text TEXT, reply_to INTEGER)")
    conn.execute("INSERT INTO messages (subject, sender, text) VALUES ('Best tea?', 'Ada', 'Which one?')")

@app.route("/save", methods=["POST"])
def save():
    f = request.form
    with connect() as conn:
        conn.execute("INSERT INTO messages (subject, sender, text, reply_to) VALUES (?, ?, ?, ?)",
                     (f["subject"], f["sender"], f["text"], f.get("reply_to") or None))
    return redirect(url_for("main"))

@app.route("/")
def main():
    with connect() as conn:
        rows = conn.execute("SELECT id, subject, reply_to FROM messages ORDER BY id").fetchall()
    return "\n".join(f"{r['id']} {r['subject']} (reply to {r['reply_to']})" for r in rows)

c = app.test_client()
c.post("/save", data={"subject": "Re: Best tea?", "sender": "Ben", "text": "Green", "reply_to": "1"})
c.post("/save", data={"subject": "Robert'); DROP TABLE messages;--", "sender": "Mallory", "text": "hi"})
print(c.get("/").text)