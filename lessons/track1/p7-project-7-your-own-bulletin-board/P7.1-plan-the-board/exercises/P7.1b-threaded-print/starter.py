import sqlite3

conn = sqlite3.connect("board.db")
conn.row_factory = sqlite3.Row
rows = conn.execute("SELECT * FROM messages ORDER BY id").fetchall()
conn.close()
