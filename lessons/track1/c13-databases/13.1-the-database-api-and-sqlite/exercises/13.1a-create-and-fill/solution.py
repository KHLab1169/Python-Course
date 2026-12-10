import sqlite3

conn = sqlite3.connect("books.db")
cur = conn.cursor()

# Start fresh each run so the books are not added twice
cur.execute("DROP TABLE IF EXISTS books")
cur.execute("CREATE TABLE books (title TEXT, author TEXT, year INTEGER)")

books = [
    ("The Hobbit", "J. R. R. Tolkien", 1937),
    ("Dune", "Frank Herbert", 1965),
    ("A Wizard of Earthsea", "Ursula K. Le Guin", 1968),
    ("The Dispossessed", "Ursula K. Le Guin", 1974),
    ("Neuromancer", "William Gibson", 1984),
]
cur.executemany("INSERT INTO books VALUES (?, ?, ?)", books)
conn.commit()

cur.execute("SELECT title, author, year FROM books ORDER BY year")
for title, author, year in cur.fetchall():
    print(f"{year}  {title:22} {author}")

conn.close()