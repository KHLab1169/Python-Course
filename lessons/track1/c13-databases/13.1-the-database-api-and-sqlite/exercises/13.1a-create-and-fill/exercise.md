# Create and fill

Create a books table with title, author and year, insert five books, and print them all.

## Hints

- sqlite3.connect("books.db") creates the file the first time. Then make a cursor and run CREATE TABLE with three columns.
- Put the five books in a list of tuples and insert them all with executemany and three ? placeholders. Call conn.commit() afterwards.
- SELECT * FROM books ORDER BY year gives every row; loop over cur.fetchall() and print each one with an f-string.

## Explanation

commit() is what writes your changes to the file; without it, the inserts vanish when the program ends. DROP TABLE IF EXISTS makes the script safe to run again, but in a real app you would create the table once and keep the data. Each row comes back as a tuple, so you can unpack it straight into names in the for loop.
