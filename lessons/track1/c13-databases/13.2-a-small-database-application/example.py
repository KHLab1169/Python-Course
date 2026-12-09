import csv
import io
import sqlite3

# io.StringIO makes a string behave like an open file
csv_text = io.StringIO(
    "city,country,population\n"
    "Montreal,Canada,1762949\n"
    "Toronto,Canada,2794356\n"
    "Lyon,France,522250\n"
    "Paris,France,2102650\n"
)
rows = [(r["city"], r["country"], int(r["population"])) for r in csv.DictReader(csv_text)]

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE cities (name TEXT, country TEXT, population INTEGER)")
conn.executemany("INSERT INTO cities VALUES (?, ?, ?)", rows)

query = "SELECT country, COUNT(*), SUM(population) FROM cities GROUP BY country"
for country, count, total in conn.execute(query):
    print(f"{country}: {count} cities, {total:,} people")