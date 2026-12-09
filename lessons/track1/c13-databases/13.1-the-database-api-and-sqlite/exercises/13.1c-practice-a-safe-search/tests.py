"""Hidden tests for exercise 13.1c, "Practice: A safe search".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Finds by part of the name, any case')
def test_finds_by_part_of_the_name_any_case():
    import sqlite3
    conn = sqlite3.connect(':memory:')
    conn.execute('CREATE TABLE books (title TEXT, author TEXT, year INTEGER)')
    conn.executemany('INSERT INTO books VALUES (?, ?, ?)', [('Dune', 'Frank Herbert', 1965), ('Emma', 'Jane Austen', 1815), ('Persuasion', 'Jane Austen', 1817), ('Neuromancer', 'William Gibson', 1984)])
    assert books_by(conn, "austen") == [("Emma", 1815), ("Persuasion", 1817)]
    assert books_by(conn, "GIBSON") == [("Neuromancer", 1984)]


@case('Oldest first')
def test_oldest_first():
    import sqlite3
    conn = sqlite3.connect(':memory:')
    conn.execute('CREATE TABLE books (title TEXT, author TEXT, year INTEGER)')
    conn.executemany('INSERT INTO books VALUES (?, ?, ?)', [('Dune', 'Frank Herbert', 1965), ('Emma', 'Jane Austen', 1815), ('Persuasion', 'Jane Austen', 1817), ('Neuromancer', 'William Gibson', 1984)])
    years = [y for _, y in books_by(conn, "")]
    assert years == sorted(years) and len(years) == 4, "an empty text matches every book, oldest first"


@case('No match')
def test_no_match():
    import sqlite3
    conn = sqlite3.connect(':memory:')
    conn.execute('CREATE TABLE books (title TEXT, author TEXT, year INTEGER)')
    conn.executemany('INSERT INTO books VALUES (?, ?, ?)', [('Dune', 'Frank Herbert', 1965), ('Emma', 'Jane Austen', 1815), ('Persuasion', 'Jane Austen', 1817), ('Neuromancer', 'William Gibson', 1984)])
    assert books_by(conn, "Tolkien") == []


@case('The text cannot change the query')
def test_the_text_cannot_change_the_query():
    import sqlite3
    conn = sqlite3.connect(':memory:')
    conn.execute('CREATE TABLE books (title TEXT, author TEXT, year INTEGER)')
    conn.executemany('INSERT INTO books VALUES (?, ?, ?)', [('Dune', 'Frank Herbert', 1965), ('Emma', 'Jane Austen', 1815), ('Persuasion', 'Jane Austen', 1817), ('Neuromancer', 'William Gibson', 1984)])
    assert books_by(conn, "x' OR '1'='1") == [], "a quote in the text must be treated as text, not SQL"
    assert books_by(conn, "'; DROP TABLE books; --") == []
    assert len(books_by(conn, "")) == 4, "the table must still be there"


@case('Uses a placeholder')
def test_uses_a_placeholder():
    assert "?" in code, "pass the text with a ? placeholder"
    assert "f\"" not in code and "f'" not in code and "%s" not in code and ".format(" not in code, "do not build the SQL from the text"
