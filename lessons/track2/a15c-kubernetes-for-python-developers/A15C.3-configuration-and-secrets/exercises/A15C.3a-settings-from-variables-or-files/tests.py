"""Hidden tests for exercise A15C.3a, "Settings from variables or files".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('From variables, with defaults', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_from_variables_with_defaults():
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

    import pathlib
    load_config = find("load_config", "config")
    def file(name, text):
        path = pathlib.Path(name).resolve()
        path.write_bytes(text.encode())
        return str(path)
    def refused(env, name):
        try:
            got = load_config(env)
        except Exception as error:
            text = str(error)
            assert name in text, f"with {env} the error should name {name}, but it is {type(error).__name__}: {text}"
            return text
        raise AssertionError(f"load_config({env}) should raise an error, but it returned {got!r}")

    got = load_config({"SECRET_KEY": "abc"})
    assert got["SECRET_KEY"] == "abc", f"SECRET_KEY should be 'abc', but it is {got['SECRET_KEY']!r}"
    assert got["SQLALCHEMY_DATABASE_URI"] == "sqlite:///shelf.db", f"without DATABASE_URL, SQLALCHEMY_DATABASE_URI should be 'sqlite:///shelf.db', but it is {got['SQLALCHEMY_DATABASE_URI']!r}"
    assert got["LOG_LEVEL"].lower() == "info", f"without LOG_LEVEL, the level should be info, but it is {got['LOG_LEVEL']!r}"
    got = load_config({"SECRET_KEY": "abc", "DATABASE_URL": "postgres://db/app", "LOG_LEVEL": "debug"})
    assert got["SQLALCHEMY_DATABASE_URI"] == "postgres://db/app", f"DATABASE_URL wasn't used: {got}"
    assert got["LOG_LEVEL"].lower() == "debug", f"LOG_LEVEL=debug wasn't used: {got}"


@case('From files', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_from_files():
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

    import pathlib
    load_config = find("load_config", "config")
    def file(name, text):
        path = pathlib.Path(name).resolve()
        path.write_bytes(text.encode())
        return str(path)
    def refused(env, name):
        try:
            got = load_config(env)
        except Exception as error:
            text = str(error)
            assert name in text, f"with {env} the error should name {name}, but it is {type(error).__name__}: {text}"
            return text
        raise AssertionError(f"load_config({env}) should raise an error, but it returned {got!r}")

    for text, wanted in [("abc\n", "abc"), ("abc", "abc"), ("  abc  \n", "  abc  "), ("abc\n\n", "abc\n")]:
        got = load_config({"SECRET_KEY_FILE": file("key", text)})["SECRET_KEY"]
        assert got == wanted, f"a file holding {text!r} should give {wanted!r} (one newline less, nothing else), but it gave {got!r}"
    got = load_config({"SECRET_KEY": "abc", "DATABASE_URL_FILE": file("db", "postgres://db/app\n")})["SQLALCHEMY_DATABASE_URI"]
    assert got == "postgres://db/app", f"DATABASE_URL_FILE should work like SECRET_KEY_FILE, but it gave {got!r}"


@case('Mistakes are refused', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_mistakes_are_refused():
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

    import pathlib
    load_config = find("load_config", "config")
    def file(name, text):
        path = pathlib.Path(name).resolve()
        path.write_bytes(text.encode())
        return str(path)
    def refused(env, name):
        try:
            got = load_config(env)
        except Exception as error:
            text = str(error)
            assert name in text, f"with {env} the error should name {name}, but it is {type(error).__name__}: {text}"
            return text
        raise AssertionError(f"load_config({env}) should raise an error, but it returned {got!r}")

    refused({}, "SECRET_KEY")
    refused({"SECRET_KEY": ""}, "SECRET_KEY")
    refused({"SECRET_KEY": "abc", "DATABASE_URL": ""}, "DATABASE_URL")
    refused({"SECRET_KEY_FILE": str(pathlib.Path("not-there").resolve())}, "SECRET_KEY")
    refused({"SECRET_KEY_FILE": file("empty", "")}, "SECRET_KEY")
    refused({"SECRET_KEY": "abc", "DATABASE_URL_FILE": file("empty", "")}, "DATABASE_URL")
    text = refused({"SECRET_KEY": "s3cret", "SECRET_KEY_FILE": file("key", "0ther-secret")}, "SECRET_KEY")
    text += refused({"SECRET_KEY": "s3cret", "LOG_LEVEL": "loud-value"}, "LOG_LEVEL")
    for value in ("s3cret", "0ther-secret", "loud-value"):
        assert value not in text, f"the error shows a value ({value}): it could end up in a log"
