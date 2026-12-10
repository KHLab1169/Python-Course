import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE stock (item TEXT PRIMARY KEY, qty INTEGER CHECK (qty >= 0))")
db.executemany("INSERT INTO stock VALUES (?, ?)", [("tea", 5), ("mugs", 2)])
db.commit()

def ship(order):
    with db:                                   # one transaction for the whole order
        for item, n in order:
            db.execute("UPDATE stock SET qty = qty - ? WHERE item = ?", (n, item))

ship([("tea", 2), ("mugs", 1)])
print("after a good order:", db.execute("SELECT * FROM stock ORDER BY item").fetchall())
try:
    ship([("tea", 1), ("mugs", 5)])            # not enough mugs: the CHECK fails
except sqlite3.IntegrityError as e:
    print("refused:", e)
print("after a bad order: ", db.execute("SELECT * FROM stock ORDER BY item").fetchall())