"""Hidden tests for exercise A8B.1b, "Every test against both stores".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Add and get', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_add_and_get():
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

    import contextlib

    def stores(check):
        """Run check(store, its class name) on a new store of each kind."""
        for name in ("MemoryStore", "SqliteStore"):
            cls = find(name, "stores")
            store = cls() if name == "MemoryStore" else cls("notes.db")
            try:
                check(store, name)
            finally:
                with contextlib.suppress(Exception):
                    store.close()

    def check(store, name):
        first, second = store.add("buy tea"), store.add("water the plants")
        assert first != second, f"{name}.add should give every note its own id, but both were {first!r}"
        for note_id, text in [(first, "buy tea"), (second, "water the plants")]:
            assert store.get(note_id) == text, f"{name}.get should return {text!r}, but it returned {store.get(note_id)!r}"
        assert store.get(second + 40) is None, f"{name}.get of an id that was never given should be None, but it was {store.get(second + 40)!r}"
    stores(check)


@case('Delete', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_delete():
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

    import contextlib

    def stores(check):
        """Run check(store, its class name) on a new store of each kind."""
        for name in ("MemoryStore", "SqliteStore"):
            cls = find(name, "stores")
            store = cls() if name == "MemoryStore" else cls("notes.db")
            try:
                check(store, name)
            finally:
                with contextlib.suppress(Exception):
                    store.close()

    def check(store, name):
        note, other = store.add("buy tea"), store.add("water the plants")
        got = store.delete(note)
        assert got == True, f"{name}.delete of a note that is there should return True, but it returned {got!r}"
        assert store.get(note) is None, f"{name} still has a note after it was deleted"
        got = store.delete(note)
        assert got is not None and got == False, f"{name}.delete of the same note a second time should return False, but it returned {got!r}"
        assert store.get(other) == "water the plants", f"{name}.delete of one note also removed another"
    stores(check)


@case('Ids are never reused', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_ids_are_never_reused():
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

    import contextlib

    def stores(check):
        """Run check(store, its class name) on a new store of each kind."""
        for name in ("MemoryStore", "SqliteStore"):
            cls = find(name, "stores")
            store = cls() if name == "MemoryStore" else cls("notes.db")
            try:
                check(store, name)
            finally:
                with contextlib.suppress(Exception):
                    store.close()

    def check(store, name):
        store.add("first")
        last = store.add("last")
        store.delete(last)
        new = store.add("new")
        assert new != last, f"{name} gave the id {last!r} of a deleted note to a new note"
    stores(check)


@case('Saved in the file', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_saved_in_the_file():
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

    import contextlib
    SqliteStore = find("SqliteStore", "stores")
    store = SqliteStore("notes.db")
    note = store.add("buy tea")
    with contextlib.suppress(AttributeError):
        store.close()
    again = SqliteStore("notes.db")
    got = again.get(note)
    with contextlib.suppress(AttributeError):
        again.close()
    assert got == "buy tea", f"a second SqliteStore on the same file should find the note, but get returned {got!r}: is the change committed?"
