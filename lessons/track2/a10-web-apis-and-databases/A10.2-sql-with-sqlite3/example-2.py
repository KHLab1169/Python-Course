import sqlite3

con = sqlite3.connect(":memory:")
con.execute("CREATE TABLE accounts (name TEXT PRIMARY KEY, balance INTEGER CHECK (balance >= 0))")
con.executemany("INSERT INTO accounts VALUES (?, ?)", [("ada", 100), ("ben", 20)])
con.commit()

def transfer(src, dst, amount):
    try:
        with con:                                 # one transaction
            con.execute("UPDATE accounts SET balance = balance + ? WHERE name = ?", (amount, dst))
            con.execute("UPDATE accounts SET balance = balance - ? WHERE name = ?", (amount, src))
        return "ok"
    except sqlite3.IntegrityError as error:
        return f"rolled back ({error})"

print(transfer("ada", "ben", 30), dict(con.execute("SELECT * FROM accounts")))
print(transfer("ben", "ada", 500), dict(con.execute("SELECT * FROM accounts")))

evil = "x' OR '1'='1"
unsafe = f"SELECT COUNT(*) FROM accounts WHERE name = '{evil}'"
print("f-string query matched", con.execute(unsafe).fetchone()[0], "rows")
print("parameter query matched", con.execute("SELECT COUNT(*) FROM accounts WHERE name = ?", (evil,)).fetchone()[0], "rows")