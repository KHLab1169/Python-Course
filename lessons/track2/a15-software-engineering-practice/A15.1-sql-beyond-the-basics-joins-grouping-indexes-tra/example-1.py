import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE authors (id INTEGER PRIMARY KEY, name TEXT);
CREATE TABLE posts (id INTEGER PRIMARY KEY, author_id INTEGER, title TEXT);
INSERT INTO authors VALUES (1, 'Ada'), (2, 'Grace'), (3, 'Linus');
INSERT INTO posts VALUES (1, 1, 'Hello'), (2, 1, 'Again'), (3, 2, 'Notes');
""")
inner = db.execute("""
    SELECT a.name, COUNT(p.id) FROM authors a
    JOIN posts p ON p.author_id = a.id GROUP BY a.id""").fetchall()
left = db.execute("""
    SELECT a.name, COUNT(p.id) FROM authors a
    LEFT JOIN posts p ON p.author_id = a.id GROUP BY a.id""").fetchall()
print("JOIN:     ", inner)
print("LEFT JOIN:", left)
print("authors with no posts:", [r[0] for r in db.execute(
    "SELECT a.name FROM authors a LEFT JOIN posts p ON p.author_id = a.id WHERE p.id IS NULL")])