import sqlite3

conn = sqlite3.connect(":memory:")      # a database that lives only in memory
cur = conn.cursor()

cur.execute("CREATE TABLE pets (name TEXT, species TEXT, age INTEGER)")
cur.executemany(
    "INSERT INTO pets VALUES (?, ?, ?)",
    [("Rex", "dog", 4), ("Tom", "cat", 7), ("Bubbles", "fish", 1)],
)
conn.commit()                           # save the changes

cur.execute("SELECT name, age FROM pets WHERE age > ? ORDER BY age", (2,))
for name, age in cur.fetchall():
    print(name, age)

conn.close()