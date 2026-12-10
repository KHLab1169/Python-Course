import csv
import sqlite3

# A sample CSV so the program runs anywhere
with open("foods.csv", "w", newline="") as f:
    f.write("name,calories\napple,95\nbanana,105\nbagel,245\nyogurt,150\nalmonds,165\n")

with open("foods.csv", newline="") as f:
    reader = csv.reader(f)
    next(reader)                                  # skip the header row
    foods = [(name, int(calories)) for name, calories in reader]

conn = sqlite3.connect("foods.db")
conn.execute("DROP TABLE IF EXISTS foods")
conn.execute("CREATE TABLE foods (name TEXT, calories INTEGER)")
conn.executemany("INSERT INTO foods VALUES (?, ?)", foods)
conn.commit()

count = conn.execute("SELECT COUNT(*) FROM foods").fetchone()[0]
print(f"Imported {count} foods")
conn.close()