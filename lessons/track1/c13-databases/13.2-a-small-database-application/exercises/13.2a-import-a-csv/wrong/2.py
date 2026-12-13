import csv
import sqlite3

with open("foods.csv", newline="") as f:
    reader = csv.reader(f)
    next(reader)
    foods = list(reader)

conn = sqlite3.connect("foods.db")
conn.execute("DROP TABLE IF EXISTS foods")
conn.execute("CREATE TABLE foods (name, calories)")
conn.executemany("INSERT INTO foods VALUES (?, ?)", foods)
conn.commit()

count = conn.execute("SELECT COUNT(*) FROM foods").fetchone()[0]
print(f"Imported {count} foods")
conn.close()
