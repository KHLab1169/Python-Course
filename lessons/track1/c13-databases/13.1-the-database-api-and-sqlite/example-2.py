import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE users (name TEXT, is_admin INTEGER)")
conn.executemany("INSERT INTO users VALUES (?, ?)", [("ada", 1), ("ben", 0), ("o'brien", 0)])

typed = "nobody' OR '1'='1"
unsafe_sql = f"SELECT name FROM users WHERE name = '{typed}'"
print("unsafe query finds:", conn.execute(unsafe_sql).fetchall())

safe = conn.execute("SELECT name FROM users WHERE name = ?", (typed,)).fetchall()
print("safe query finds:  ", safe)

print(conn.execute("SELECT is_admin FROM users WHERE name = ?", ("o'brien",)).fetchone())