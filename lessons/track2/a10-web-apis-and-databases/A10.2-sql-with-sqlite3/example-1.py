import sqlite3

con = sqlite3.connect(":memory:")
con.row_factory = sqlite3.Row
con.executescript("""
PRAGMA foreign_keys = ON;
CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT NOT NULL, city TEXT);
CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers(id),
    total REAL NOT NULL
);
CREATE INDEX idx_orders_customer ON orders(customer_id);
""")
con.executemany("INSERT INTO customers (name, city) VALUES (?, ?)",
                [("Ada", "Montréal"), ("Ben", "Toronto"), ("Cy", "Montréal")])
con.executemany("INSERT INTO orders (customer_id, total) VALUES (?, ?)",
                [(1, 30.0), (1, 12.5), (2, 99.0), (3, 8.0), (1, 4.5)])

rows = con.execute("""
    SELECT c.city, COUNT(o.id) AS orders, ROUND(SUM(o.total), 2) AS revenue
    FROM orders o JOIN customers c ON c.id = o.customer_id
    GROUP BY c.city HAVING revenue > 20 ORDER BY revenue DESC
""").fetchall()
for r in rows:
    print(dict(r))

plan = con.execute("EXPLAIN QUERY PLAN SELECT * FROM orders WHERE customer_id = ?", (1,)).fetchall()
print("uses the index:", any("idx_orders_customer" in row[3] for row in plan))
try:
    con.execute("INSERT INTO orders (customer_id, total) VALUES (?, ?)", (99, 1.0))
except sqlite3.IntegrityError as error:
    print("IntegrityError:", error)