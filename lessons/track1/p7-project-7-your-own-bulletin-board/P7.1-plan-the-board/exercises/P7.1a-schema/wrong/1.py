import sqlite3

conn = sqlite3.connect("board.db")
conn.execute("""
    CREATE TABLE IF NOT EXISTS messages (
        id       INTEGER PRIMARY KEY AUTOINCREMENT,
        subject  TEXT NOT NULL,
        sender   TEXT NOT NULL,
        text     TEXT NOT NULL,
        reply_to INTEGER REFERENCES messages(id),
        created  TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
    )
""")

# Only add the samples once, even if you run this script again.
count = conn.execute("SELECT COUNT(*) FROM messages").fetchone()[0]
if count == 0:
    sql = "INSERT INTO messages (subject, sender, text, reply_to) VALUES (?, ?, ?, ?)"
    cur = conn.execute(sql, ("Welcome!", "Ana", "This is the first post on our board.", None))
    first_id = conn.lastrowid                     # id the database gave the new row
    cur = conn.execute(sql, ("Re: Welcome!", "Ben", "Glad to be here.", first_id))
    conn.execute(sql, ("Re: Re: Welcome!", "Ana", "Make yourself at home.", cur.lastrowid))
    conn.commit()                                # save the changes to the file

for row in conn.execute("SELECT id, subject, sender, reply_to FROM messages"):
    print(row)
conn.close()
