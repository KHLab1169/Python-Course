import sqlite3

conn = sqlite3.connect(":memory:")      # a database that lives only in memory
conn.row_factory = sqlite3.Row          # rows can be read by column name
conn.execute("CREATE TABLE notes (id INTEGER PRIMARY KEY, text TEXT, parent INTEGER)")
conn.execute("INSERT INTO notes (text, parent) VALUES (?, ?)", ("Shopping", None))
conn.execute("INSERT INTO notes (text, parent) VALUES (?, ?)", ("Bread", 1))
conn.execute("INSERT INTO notes (text, parent) VALUES (?, ?)", ("Milk", 1))

for row in conn.execute("SELECT * FROM notes WHERE parent IS NULL"):
    print("Top level:", row["text"])
for row in conn.execute("SELECT * FROM notes WHERE parent = ?", (1,)):
    print("  under 1:", row["text"])
