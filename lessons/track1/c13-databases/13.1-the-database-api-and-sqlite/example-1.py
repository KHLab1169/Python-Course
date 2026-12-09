import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE books (title TEXT, author TEXT, year INTEGER, rating REAL)")
books = [
    ("Dune", "Frank Herbert", 1965, 4.5),
    ("Emma", "Jane Austen", 1815, 4.1),
    ("Neuromancer", "William Gibson", 1984, 4.0),
    ("Persuasion", "Jane Austen", 1817, 4.3),
]
with conn:
    conn.executemany("INSERT INTO books VALUES (?, ?, ?, ?)", books)

for title, year in conn.execute("SELECT title, year FROM books WHERE year < 1900 ORDER BY year"):
    print(year, title)

count, avg = conn.execute("SELECT COUNT(*), AVG(rating) FROM books WHERE author = ?", ("Jane Austen",)).fetchone()
print(f"Austen: {count} books, average rating {avg:.1f}")