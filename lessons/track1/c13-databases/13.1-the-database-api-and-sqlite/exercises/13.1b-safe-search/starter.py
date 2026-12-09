import sqlite3

conn = sqlite3.connect(':memory:')
cur = conn.cursor()
cur.execute('CREATE TABLE books (title TEXT, author TEXT, year INTEGER)')
cur.executemany('INSERT INTO books VALUES (?, ?, ?)', [
    ('Dune', 'Frank Herbert', 1965),
    ('A Wizard of Earthsea', 'Ursula K. Le Guin', 1968),
    ('The Dispossessed', 'Ursula K. Le Guin', 1974),
])
# Ask for an author and print their books using a ? placeholder
