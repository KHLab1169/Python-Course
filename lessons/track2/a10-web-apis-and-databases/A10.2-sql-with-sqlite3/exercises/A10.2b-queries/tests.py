"""Hidden tests for exercise A10.2b, "Queries".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Joins, groups and HAVING', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\nimport sqlite3\nqueries = sqlite3.queries = []\nconnect = sqlite3.connect\ndef logged(*args, **more):\n    con = connect(*args, **more)\n    con.set_trace_callback(queries.append)\n    return con\nsqlite3.connect = logged\n")
def test_joins_groups_and_having():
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

    import re, sqlite3
    for wanted, pattern in [("a JOIN", r"\bjoin\b"), ("GROUP BY", r"\bgroup\s+by\b"), ("HAVING", r"\bhaving\b")]:
        assert any(re.search(pattern, q.lower()) for q in sqlite3.queries), f"none of the queries your program ran uses {wanted}"
    assert out.strip(), "the program printed nothing: print the rows of each query"


@case('The search finds titles', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\nimport sqlite3\nqueries = sqlite3.queries = []\nconnect = sqlite3.connect\ndef logged(*args, **more):\n    con = connect(*args, **more)\n    con.set_trace_callback(queries.append)\n    return con\nsqlite3.connect = logged\n")
def test_the_search_finds_titles():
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

    search = find("search_books", "bookshop")
    titles = list(search(""))
    assert titles, "search_books('') should return every title, because every title contains an empty text; it returned none"
    assert all(isinstance(t, str) for t in titles), f"search_books should return titles (texts), but it returned {titles[:2]!r}"
    for title in titles:
        for term in (title, title[1:5]):
            got = list(search(term))
            assert title in got, f"search_books({term!r}) should find {title!r}, but it returned {got!r}"
            assert all(term.lower() in t.lower() for t in got), f"search_books({term!r}) also returned titles without that text: {got!r}"


@case('An injection finds nothing', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\nimport sqlite3\nqueries = sqlite3.queries = []\nconnect = sqlite3.connect\ndef logged(*args, **more):\n    con = connect(*args, **more)\n    con.set_trace_callback(queries.append)\n    return con\nsqlite3.connect = logged\n")
def test_an_injection_finds_nothing():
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

    search = find("search_books", "bookshop")
    everything = list(search(""))
    for term in ["' OR 1=1 --", "x' OR '1'='1", "' UNION SELECT name FROM authors --"]:
        got = list(search(term))
        assert got == [], f"search_books({term!r}) should find nothing, because no title contains that text, but it returned {got!r}"
    got = list(search("'"))
    assert all("'" in t for t in got), f"search_books with a single quote should only find titles with a quote in them, but it returned {got!r}"
    assert list(search("")) == everything, "the books changed after the injection attempts"
