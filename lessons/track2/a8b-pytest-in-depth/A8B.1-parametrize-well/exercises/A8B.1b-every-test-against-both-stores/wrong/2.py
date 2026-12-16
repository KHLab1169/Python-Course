# --- stores.py ---
import sqlite3


class MemoryStore:
    def __init__(self):
        self.notes = {}
        self.last_id = 0

    def add(self, text):
        note_id = len(self.notes) + 1
        self.notes[note_id] = text
        return note_id

    def get(self, note_id):
        return self.notes.get(note_id)

    def delete(self, note_id):
        return self.notes.pop(note_id, None) is not None

    def close(self):
        pass


class SqliteStore:
    def __init__(self, path):
        self.db = sqlite3.connect(path)
        self.db.execute("CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY AUTOINCREMENT, text TEXT)")

    def add(self, text):
        with self.db:
            return self.db.execute("INSERT INTO notes (text) VALUES (?)", (text,)).lastrowid

    def get(self, note_id):
        row = self.db.execute("SELECT text FROM notes WHERE id = ?", (note_id,)).fetchone()
        return row[0] if row else None

    def delete(self, note_id):
        with self.db:
            return self.db.execute("DELETE FROM notes WHERE id = ?", (note_id,)).rowcount == 1

    def close(self):
        self.db.close()

# --- test_stores.py ---
import pytest

from stores import MemoryStore, SqliteStore


@pytest.fixture(params=["memory", "sqlite"])
def store(request, tmp_path):
    s = MemoryStore() if request.param == "memory" else SqliteStore(tmp_path / "notes.db")
    yield s
    s.close()


def test_add_then_get(store):
    note = store.add("buy tea")
    assert store.get(note) == "buy tea"


def test_get_missing_is_none(store):
    assert store.get(42) is None


def test_delete_twice(store):
    note = store.add("x")
    assert store.delete(note) is True
    assert store.delete(note) is False


def test_ids_are_not_reused_after_delete(store):
    first = store.add("a")
    store.delete(first)
    assert store.add("b") != first
