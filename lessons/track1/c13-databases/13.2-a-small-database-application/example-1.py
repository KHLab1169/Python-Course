import csv
import sqlite3
from pathlib import Path

Path("sales.csv").write_text("""date,shop,product,qty,price
2026-11-02,Montreal,tea,10,4.5
2026-11-02,Toronto,tea,4,4.5
2026-11-03,Montreal,cake,6,3.25
2026-11-05,Toronto,coffee,12,3.0
2026-11-06,Montreal,coffee,9,3.0
2026-11-07,Toronto,cake,2,3.25
""")

conn = sqlite3.connect(":memory:")
conn.row_factory = sqlite3.Row
conn.execute("CREATE TABLE sales (date TEXT, shop TEXT, product TEXT, qty INTEGER, price REAL)")
with open("sales.csv", newline="") as f, conn:
    rows = [(r["date"], r["shop"], r["product"], int(r["qty"]), float(r["price"])) for r in csv.DictReader(f)]
    conn.executemany("INSERT INTO sales VALUES (?, ?, ?, ?, ?)", rows)

print("Revenue per shop:")
for row in conn.execute("SELECT shop, SUM(qty * price) AS revenue FROM sales GROUP BY shop ORDER BY revenue DESC"):
    print(f"  {row['shop']:<9} {row['revenue']:>7.2f}")

best = conn.execute("SELECT product, SUM(qty) AS units FROM sales GROUP BY product ORDER BY units DESC LIMIT 1").fetchone()
print("Best seller:", best["product"], best["units"], "units")