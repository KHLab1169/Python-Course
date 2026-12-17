import sqlite3

conn = sqlite3.connect("board.db")
conn.row_factory = sqlite3.Row
rows = conn.execute("SELECT * FROM messages ORDER BY id").fetchall()
conn.close()

# Group the messages by the message they reply to.
# Thread starters have reply_to = None.
children = {}
for row in rows:
    children.setdefault(row["reply_to"], []).append(row)

def print_thread(parent_id, depth):
    """Print the replies to parent_id, then their replies, indented."""
    for msg in children.get(parent_id, []):
        print("    " * depth + f"{msg['subject']} ({msg['sender']})")
        print_thread(msg["id"], depth + 1)       # the replies to this message

for row in rows:
    print("    " * bool(row["reply_to"]) + row["subject"])
