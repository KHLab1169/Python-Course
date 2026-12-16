# --- bookshop.py ---
import sqlite3

con = sqlite3.connect(":memory:")


def search_books(term):
    """The titles that contain the term."""
    return []
