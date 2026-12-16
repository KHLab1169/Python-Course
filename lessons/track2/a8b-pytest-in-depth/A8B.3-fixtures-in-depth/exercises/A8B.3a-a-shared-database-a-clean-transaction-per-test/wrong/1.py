# --- library.py ---
SCHEMA = "CREATE TABLE books (title TEXT PRIMARY KEY, copies INTEGER NOT NULL CHECK (copies >= 0))"


def add_book(db, title, copies):
    db.execute("INSERT INTO books VALUES (?, ?)", (title, copies))


def copies(db, title):
    row = db.execute("SELECT copies FROM books WHERE title = ?", (title,)).fetchone()
    if row is None:
        raise LookupError(f"no book called {title!r}")
    return row[0]


def lend(db, title):
    if copies(db, title) == 0:
        raise LookupError(f"no copies of {title!r} left")
    db.execute("UPDATE books SET copies = copies - 1 WHERE title = ?", (title,))
    db.commit()

# --- conftest.py ---
import sqlite3

import pytest

from library import SCHEMA, add_book


@pytest.fixture(scope="session")
def db_path(tmp_path_factory):
    path = tmp_path_factory.mktemp("data") / "library.db"
    setup = sqlite3.connect(path)
    with setup:
        setup.execute(SCHEMA)
        add_book(setup, "Dune", 1)
        add_book(setup, "Emma", 3)
    setup.close()
    return path


@pytest.fixture
def db(db_path):
    conn = sqlite3.connect(db_path, isolation_level=None)
    conn.execute("BEGIN")
    yield conn
    conn.execute("ROLLBACK")
    conn.close()

# --- test_library.py ---
import pytest

from library import add_book, copies, lend


def test_lend_the_last_copy(db):
    lend(db, "Dune")
    assert copies(db, "Dune") == 0


def test_last_copy_is_back_for_the_next_test(db):
    lend(db, "Dune")
    with pytest.raises(LookupError, match="no copies"):
        lend(db, "Dune")


def test_lend_one_of_three(db):
    lend(db, "Emma")
    assert copies(db, "Emma") == 2


def test_new_book_is_gone_afterwards(db):
    add_book(db, "Persuasion", 2)
    assert copies(db, "Persuasion") == 2


def test_unknown_book(db):
    with pytest.raises(LookupError, match="no book"):
        copies(db, "Persuasion")
