# --- stores.py ---
import sqlite3


class MemoryStore:
    pass


class SqliteStore:
    def __init__(self, path):
        pass

# --- test_stores.py ---
import pytest

from stores import MemoryStore, SqliteStore
