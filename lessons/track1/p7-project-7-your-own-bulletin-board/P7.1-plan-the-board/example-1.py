import sqlite3

db = sqlite3.connect(":memory:")
db.row_factory = sqlite3.Row
db.execute("""CREATE TABLE messages (
    id INTEGER PRIMARY KEY, subject TEXT, sender TEXT, reply_to INTEGER)""")
rows = [("Best tea?", "Ada", None), ("Green, obviously", "Ben", 1), ("No, black!", "Cy", 2),
        ("Lost umbrella", "Dee", None), ("Rooibos", "Eve", 1)]
db.executemany("INSERT INTO messages (subject, sender, reply_to) VALUES (?, ?, ?)", rows)

for row in db.execute("SELECT * FROM messages WHERE reply_to IS NULL"):
    print("thread:", row["id"], row["subject"])
print("replies to 1:", [r["subject"] for r in db.execute("SELECT subject FROM messages WHERE reply_to = ?", (1,))])
print("= NULL finds", len(db.execute("SELECT * FROM messages WHERE reply_to = NULL").fetchall()), "rows")