"""Hidden tests for exercise A15B.3a, "Load settings safely".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Good settings and defaults', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_good_settings_and_defaults():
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

    load_settings = find("load_settings", "settings")
    KEY, URL = "k" * 32, "postgres://app:Tr0ub4dor3@db:5432/app"
    GOOD = {"SECRET_KEY": KEY, "DATABASE_URL": URL}
    def refused(env):
        """The text of the error that load_settings raises."""
        try:
            got = load_settings(env)
        except Exception as error:
            assert type(error).__name__ == "SettingsError", f"load_settings should raise SettingsError, but it raised {type(error).__name__}: {error}"
            return str(error)
        raise AssertionError(f"load_settings should raise SettingsError for {env}, but it returned a result")

    s = load_settings(GOOD)
    assert (s.secret_key, s.database_url) == (KEY, URL), "secret_key and database_url should be the values from the environment"
    assert s.debug is False, f"without DEBUG, debug should be False, but it is {s.debug!r}"
    assert s.port == 8000, f"without PORT, port should be 8000, but it is {s.port!r}"
    for text, value in [("true", True), ("TRUE", True), ("1", True), ("false", False), ("False", False), ("0", False)]:
        got = load_settings({**GOOD, "DEBUG": text}).debug
        assert got is value, f"DEBUG={text} should give {value}, but it gave {got!r}"
    for text in ("1", "8080", "65535"):
        got = load_settings({**GOOD, "PORT": text}).port
        assert got == int(text), f"PORT={text} should give {int(text)}, but it gave {got!r}"


@case('Each bad setting is refused', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_each_bad_setting_is_refused():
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

    load_settings = find("load_settings", "settings")
    KEY, URL = "k" * 32, "postgres://app:Tr0ub4dor3@db:5432/app"
    GOOD = {"SECRET_KEY": KEY, "DATABASE_URL": URL}
    def refused(env):
        """The text of the error that load_settings raises."""
        try:
            got = load_settings(env)
        except Exception as error:
            assert type(error).__name__ == "SettingsError", f"load_settings should raise SettingsError, but it raised {type(error).__name__}: {error}"
            return str(error)
        raise AssertionError(f"load_settings should raise SettingsError for {env}, but it returned a result")

    for name, value in [("SECRET_KEY", None), ("SECRET_KEY", ""), ("SECRET_KEY", "k" * 31), ("DATABASE_URL", None), ("DEBUG", "yes"), ("DEBUG", "2"), ("PORT", "0"), ("PORT", "65536"), ("PORT", "80a"), ("PORT", "-1"), ("PORT", "80.5")]:
        env = {**GOOD, name: value}
        if value is None:
            del env[name]
        text = refused(env)
        assert name in text, f"with {name}={value!r} the error should name {name}, but it says {text!r}"


@case('Every problem at once', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_every_problem_at_once():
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

    load_settings = find("load_settings", "settings")
    KEY, URL = "k" * 32, "postgres://app:Tr0ub4dor3@db:5432/app"
    GOOD = {"SECRET_KEY": KEY, "DATABASE_URL": URL}
    def refused(env):
        """The text of the error that load_settings raises."""
        try:
            got = load_settings(env)
        except Exception as error:
            assert type(error).__name__ == "SettingsError", f"load_settings should raise SettingsError, but it raised {type(error).__name__}: {error}"
            return str(error)
        raise AssertionError(f"load_settings should raise SettingsError for {env}, but it returned a result")

    text = refused({"SECRET_KEY": "s3cr3t-but-short", "DEBUG": "nope-value", "PORT": "99999"})
    for name in ("SECRET_KEY", "DATABASE_URL", "DEBUG", "PORT"):
        assert name in text, f"all four settings are wrong, but the error doesn't name {name}: {text!r}"
    for value in ("s3cr3t", "nope-value", "99999"):
        assert value not in text, f"the error shows a value ({value}): it could end up in a log"


@case('The repr hides the secrets', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_the_repr_hides_the_secrets():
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

    load_settings = find("load_settings", "settings")
    KEY, URL = "k" * 32, "postgres://app:Tr0ub4dor3@db:5432/app"
    GOOD = {"SECRET_KEY": KEY, "DATABASE_URL": URL}
    def refused(env):
        """The text of the error that load_settings raises."""
        try:
            got = load_settings(env)
        except Exception as error:
            assert type(error).__name__ == "SettingsError", f"load_settings should raise SettingsError, but it raised {type(error).__name__}: {error}"
            return str(error)
        raise AssertionError(f"load_settings should raise SettingsError for {env}, but it returned a result")

    for shown in (repr(load_settings(GOOD)), str(load_settings(GOOD))):
        assert KEY not in shown, f"printing the settings shows the secret key: {shown}"
        assert "Tr0ub4dor3" not in shown, f"printing the settings shows the database password: {shown}"
        assert "Settings" in shown, f"the repr should say it's a Settings object, but it is {shown!r}"
    repr(load_settings({**GOOD, "DATABASE_URL": "sqlite:///app.db"}))
