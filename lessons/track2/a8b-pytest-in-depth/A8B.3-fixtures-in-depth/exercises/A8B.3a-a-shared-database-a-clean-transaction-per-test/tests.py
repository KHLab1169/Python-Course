"""Hidden tests for exercise A8B.3a, "A shared database, a clean transaction per test".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Counts copies', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_counts_copies():
    def find(name, module):
        import importlib.util, pathlib, sys
        if name in ns:
            return ns[name]
        files = [p for p in pathlib.Path(".").rglob("*.py") if not p.name.startswith(("test_", "conftest"))]
        for path in sorted(files, key=lambda p: p.stem != module and p.parent.name != module):
            parts = path.with_suffix("").parts
            if parts[-1] == "__init__":
                parts = parts[:-1]
            for start in range(len(parts)):
                sys.path.insert(0, str(pathlib.Path(*path.parts[:start]).resolve()))
                try:
                    found = importlib.import_module(".".join(parts[start:]))
                except ImportError:
                    continue
                if hasattr(found, name):
                    return getattr(found, name)
        raise AssertionError(f"Define {name} in {module}.py (the task names it)")

    import sqlite3
    SCHEMA, add_book, lend, copies = (find(name, "library") for name in ("SCHEMA", "add_book", "lend", "copies"))
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.executescript(SCHEMA)
    db.execute("BEGIN")
    add_book(db, "Dune", 1)
    add_book(db, "Emma", 3)
    assert db.in_transaction, "add_book ended the transaction: leave commit to the caller, or the fixture's rollback can't undo the change"

    for title, n in [("Dune", 1), ("Emma", 3)]:
        assert copies(db, title) == n, f"after adding {title} with {n} copies, copies should return {n}, but it returned {copies(db, title)!r}"


@case('Lends a copy', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_lends_a_copy():
    def find(name, module):
        import importlib.util, pathlib, sys
        if name in ns:
            return ns[name]
        files = [p for p in pathlib.Path(".").rglob("*.py") if not p.name.startswith(("test_", "conftest"))]
        for path in sorted(files, key=lambda p: p.stem != module and p.parent.name != module):
            parts = path.with_suffix("").parts
            if parts[-1] == "__init__":
                parts = parts[:-1]
            for start in range(len(parts)):
                sys.path.insert(0, str(pathlib.Path(*path.parts[:start]).resolve()))
                try:
                    found = importlib.import_module(".".join(parts[start:]))
                except ImportError:
                    continue
                if hasattr(found, name):
                    return getattr(found, name)
        raise AssertionError(f"Define {name} in {module}.py (the task names it)")

    import sqlite3
    SCHEMA, add_book, lend, copies = (find(name, "library") for name in ("SCHEMA", "add_book", "lend", "copies"))
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.executescript(SCHEMA)
    db.execute("BEGIN")
    add_book(db, "Dune", 1)
    add_book(db, "Emma", 3)
    assert db.in_transaction, "add_book ended the transaction: leave commit to the caller, or the fixture's rollback can't undo the change"

    lend(db, "Emma")
    assert copies(db, "Emma") == 2, f"Emma had 3 copies and one was lent, so 2 should be left, but copies returned {copies(db, 'Emma')!r}"
    assert copies(db, "Dune") == 1, f"lending Emma changed the number of copies of Dune to {copies(db, 'Dune')!r}"


@case('No copies left', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_no_copies_left():
    def find(name, module):
        import importlib.util, pathlib, sys
        if name in ns:
            return ns[name]
        files = [p for p in pathlib.Path(".").rglob("*.py") if not p.name.startswith(("test_", "conftest"))]
        for path in sorted(files, key=lambda p: p.stem != module and p.parent.name != module):
            parts = path.with_suffix("").parts
            if parts[-1] == "__init__":
                parts = parts[:-1]
            for start in range(len(parts)):
                sys.path.insert(0, str(pathlib.Path(*path.parts[:start]).resolve()))
                try:
                    found = importlib.import_module(".".join(parts[start:]))
                except ImportError:
                    continue
                if hasattr(found, name):
                    return getattr(found, name)
        raise AssertionError(f"Define {name} in {module}.py (the task names it)")

    import sqlite3
    SCHEMA, add_book, lend, copies = (find(name, "library") for name in ("SCHEMA", "add_book", "lend", "copies"))
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.executescript(SCHEMA)
    db.execute("BEGIN")
    add_book(db, "Dune", 1)
    add_book(db, "Emma", 3)
    assert db.in_transaction, "add_book ended the transaction: leave commit to the caller, or the fixture's rollback can't undo the change"

    lend(db, "Dune")
    try:
        lend(db, "Dune")
    except LookupError:
        pass
    else:
        raise AssertionError("lending Dune a second time should raise LookupError, because its only copy is out")
    assert copies(db, "Dune") == 0, f"0 copies of Dune should be left, but copies returned {copies(db, 'Dune')!r}"


@case('A rollback undoes everything', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_a_rollback_undoes_everything():
    def find(name, module):
        import importlib.util, pathlib, sys
        if name in ns:
            return ns[name]
        files = [p for p in pathlib.Path(".").rglob("*.py") if not p.name.startswith(("test_", "conftest"))]
        for path in sorted(files, key=lambda p: p.stem != module and p.parent.name != module):
            parts = path.with_suffix("").parts
            if parts[-1] == "__init__":
                parts = parts[:-1]
            for start in range(len(parts)):
                sys.path.insert(0, str(pathlib.Path(*path.parts[:start]).resolve()))
                try:
                    found = importlib.import_module(".".join(parts[start:]))
                except ImportError:
                    continue
                if hasattr(found, name):
                    return getattr(found, name)
        raise AssertionError(f"Define {name} in {module}.py (the task names it)")

    import sqlite3
    SCHEMA, add_book, lend, copies = (find(name, "library") for name in ("SCHEMA", "add_book", "lend", "copies"))
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.executescript(SCHEMA)
    db.execute("BEGIN")
    add_book(db, "Dune", 1)
    add_book(db, "Emma", 3)
    assert db.in_transaction, "add_book ended the transaction: leave commit to the caller, or the fixture's rollback can't undo the change"

    db.execute("COMMIT")
    db.execute("BEGIN")
    lend(db, "Emma")
    assert db.in_transaction, "lend ended the transaction: leave commit to the caller, or the fixture's rollback can't undo the change"
    db.execute("ROLLBACK")
    assert copies(db, "Emma") == 3, f"after a rollback Emma should have its 3 copies again, but copies returned {copies(db, 'Emma')!r}"
