import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE books (title TEXT, author TEXT, year INTEGER)")
cur.executemany("INSERT INTO books VALUES (?, ?, ?)", [
    ("Dune", "Frank Herbert", 1965),
    ("A Wizard of Earthsea", "Ursula K. Le Guin", 1968),
    ("The Dispossessed", "Ursula K. Le Guin", 1974),
])

author = input("Author: ")

# The ? placeholder: sqlite3 passes the text as data, never as SQL
cur.execute("SELECT title, year FROM books WHERE author = ? ORDER BY year", (author,))
rows = cur.fetchall()

if rows:
    for title, year in rows:
        print(f"{title} ({year})")
else:
    print("No books by", author)

# Why not an f-string? If someone typed:  x' OR '1'='1
# the query f"... WHERE author = '{author}'" would become
#   ... WHERE author = 'x' OR '1'='1'
# which matches every row. With ?, that text is just an author name.