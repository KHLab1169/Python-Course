import sqlite3

con = sqlite3.connect(":memory:")
con.row_factory = sqlite3.Row  # rows behave like dicts and tuples
con.execute("CREATE TABLE accounts (name TEXT PRIMARY KEY, balance INTEGER NOT NULL CHECK (balance >= 0))")
con.executemany("INSERT INTO accounts VALUES (?, ?)", [("ana", 100), ("ben", 20)])
con.commit()


def transfer(src, dst, amount):
    try:
        with con:  # commits on success, rolls back on any exception
            con.execute("UPDATE accounts SET balance = balance + ? WHERE name = ?", (amount, dst))
            con.execute("UPDATE accounts SET balance = balance - ? WHERE name = ?", (amount, src))
    except sqlite3.IntegrityError as e:
        print("refused:", e)


transfer("ana", "ben", 30)
transfer("ben", "ana", 500)  # would go negative: CHECK fails, both updates roll back
for row in con.execute("SELECT name, balance FROM accounts ORDER BY name"):
    print(row["name"], row["balance"])
