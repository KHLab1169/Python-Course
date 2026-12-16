"""Hidden tests for exercise A10.2a, "Schema".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Tables for authors, books and orders', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_tables_for_authors_books_and_orders():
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
    con = sqlite3.connect(":memory:")
    try:
        con.executescript(find("SCHEMA", "schema"))
    except sqlite3.Error as error:
        raise AssertionError(f"SQLite can't run your SCHEMA: {error}") from None
    tables = [name for (name,) in con.execute("SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite_%'")]
    assert tables, "SCHEMA makes no tables"
    links = {t: [(row[2], row[3]) for row in con.execute(f'PRAGMA foreign_key_list("{t}")')] for t in tables}  # (other table, column)

    for word in ("author", "book", "order"):
        assert any(word in t.lower() for t in tables), f"there is no table for {word}s; your tables are {tables}"
    for t in tables:
        assert any(row[5] for row in con.execute(f'PRAGMA table_info("{t}")')), f"the table {t} has no primary key"


@case('Foreign keys join them', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_foreign_keys_join_them():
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
    con = sqlite3.connect(":memory:")
    try:
        con.executescript(find("SCHEMA", "schema"))
    except sqlite3.Error as error:
        raise AssertionError(f"SQLite can't run your SCHEMA: {error}") from None
    tables = [name for (name,) in con.execute("SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite_%'")]
    assert tables, "SCHEMA makes no tables"
    links = {t: [(row[2], row[3]) for row in con.execute(f'PRAGMA foreign_key_list("{t}")')] for t in tables}  # (other table, column)

    for t, found in links.items():
        for other, column in found:
            assert other.lower() in [x.lower() for x in tables], f"{t}.{column} refers to a table {other}, which doesn't exist"
    def leads(start, end):
        """Can you follow the foreign keys from a table about one thing to a table about the other?"""
        pairs = {(a.lower(), b.lower()) for a, found in links.items() for b, _ in found}
        pairs |= {(b, a) for a, b in pairs}
        seen = {t.lower() for t in tables if start in t.lower()}
        while True:
            more = {b for a, b in pairs if a in seen} - seen
            if not more:
                return any(end in t for t in seen)
            seen |= more
    assert leads("author", "book"), "no foreign key joins books to their authors"
    assert leads("order", "book"), "no foreign keys join orders to books"
    assert any(len({other.lower() for other, _ in found}) >= 2 for found in links.values()), "an order has many books and a book is in many orders: that needs a table with a foreign key to each"


@case('Foreign keys have an index', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_foreign_keys_have_an_index():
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
    con = sqlite3.connect(":memory:")
    try:
        con.executescript(find("SCHEMA", "schema"))
    except sqlite3.Error as error:
        raise AssertionError(f"SQLite can't run your SCHEMA: {error}") from None
    tables = [name for (name,) in con.execute("SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite_%'")]
    assert tables, "SCHEMA makes no tables"
    links = {t: [(row[2], row[3]) for row in con.execute(f'PRAGMA foreign_key_list("{t}")')] for t in tables}  # (other table, column)

    for t in tables:
        info = list(con.execute(f'PRAGMA table_info("{t}")'))
        first = {row[1].lower() for row in info if row[5] == 1}
        for row in con.execute(f'PRAGMA index_list("{t}")').fetchall():
            columns = list(con.execute(f'PRAGMA index_info("{row[1]}")'))
            if columns and columns[0][2]:
                first.add(columns[0][2].lower())
        for other, column in links[t]:
            assert column.lower() in first, f"{t}.{column} refers to {other}, but no index starts with it, so finding the {t} rows of one {other} row reads the whole table"
