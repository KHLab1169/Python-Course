"""Hidden tests for exercise A8B.2b, "Make a stale xfail fail loudly".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('The two bugs are still there', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_the_two_bugs_are_still_there():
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

    average, title_case = find("average_word_length", "text"), find("title_case", "text")
    assert average("tea time") == 3.5, f'average_word_length("tea time") should be 3.5, but it was {average("tea time")!r}'
    try:
        got = average("")
    except Exception:
        pass
    else:
        raise AssertionError(f'average_word_length("") should still crash (the known bug that its xfail is about), but it returned {got!r}')
    got = title_case("it's tea time")
    assert got == "It'S Tea Time", f'title_case("it\'s tea time") should still give "It\'S Tea Time" (the known bug), but it gave {got!r}'


@case('truncate is fixed', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_truncate_is_fixed():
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

    truncate = find("truncate", "text")
    assert truncate("hello", 0) != "hello", 'truncate("hello", 0) still returns the whole text: this bug should be fixed'
    assert truncate("hello", 10) == "hello", f'truncate("hello", 10) has room for the whole text, but it returned {truncate("hello", 10)!r}'
    assert truncate("hello world", 6) != "hello world", 'truncate("hello world", 6) returned the whole text'


@case('A stale xfail fails the run', static=True, setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_a_stale_xfail_fails_the_run():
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

    import re, tomllib

    parts = re.split(r"(?m)^#\s*-{2,}\s*([\w./-]+)\s*-{2,}\s*$", code)
    files = {name.split("/")[-1]: text for name, text in zip(parts[1::2], parts[2::2])}
    assert "pyproject.toml" in files, "Add a section for your pyproject.toml, starting with the line  # --- pyproject.toml ---"
    tool = tomllib.loads(files["pyproject.toml"]).get("tool", {})
    pytest_settings = tool.get("pytest", {}).get("ini_options") or tool.get("pytest", {})
    assert pytest_settings, "pyproject.toml has no [tool.pytest.ini_options] table"
    options = pytest_settings.get("addopts", "")
    options = options if isinstance(options, str) else " ".join(options)

    assert pytest_settings.get("xfail_strict") in (True, "true", "1") or pytest_settings.get("strict") is True, "set xfail_strict = true under [tool.pytest.ini_options]"
