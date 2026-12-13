import csv
import sqlite3

with open("foods.csv", newline="") as f:
    foods = [(name, calories) for name, calories in csv.reader(f)]

conn = sqlite3.connect("foods.db")
conn.execute("DROP TABLE IF EXISTS foods")
conn.execute("CREATE TABLE foods (name TEXT, calories INTEGER)")
conn.executemany("INSERT INTO foods VALUES (?, ?)", foods)
conn.commit()

count = conn.execute("SELECT COUNT(*) FROM foods").fetchone()[0]
print(f"Imported {count} foods")
conn.close()
