# --- library.py ---
SCHEMA = ""


def add_book(db, title, copies):
    pass


def copies(db, title):
    pass


def lend(db, title):
    pass

# --- conftest.py ---
import sqlite3

import pytest

# --- test_library.py ---
import pytest

from library import add_book, copies, lend
