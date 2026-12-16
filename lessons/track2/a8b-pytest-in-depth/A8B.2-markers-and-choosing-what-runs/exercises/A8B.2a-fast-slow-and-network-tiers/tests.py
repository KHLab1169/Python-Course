"""Hidden tests for exercise A8B.2a, "Fast, slow and network tiers".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Converts money', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_converts_money():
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

    convert = find("convert", "money")
    for amount, rate, expected in [(10, 0.923, 9.23), (0, 1.5, 0), (10, 0.9266, 9.27), (2, 1.5, 3)]:
        got = convert(amount, rate)
        assert abs(float(got) - expected) < 1e-9, f"convert({amount}, {rate}) should be {expected}, rounded to cents, but it was {got!r}"


@case('Reads rates', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_reads_rates():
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

    parse_rates = find("parse_rates", "money")
    got = parse_rates("EUR 0.92\nGBP 0.79\n")
    try:
        rates = {name: float(rate) for name, rate in dict(got).items()}
    except (TypeError, ValueError):
        raise AssertionError(f"parse_rates should return a dictionary of codes and rates, but it returned {got!r}") from None
    assert rates == {"EUR": 0.92, "GBP": 0.79}, f"parse_rates of the lines EUR 0.92 and GBP 0.79 should give both rates, but it gave {got!r}"


@case('The settings in pyproject.toml', static=True, setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_the_settings_in_pyproject_toml():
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

    markers = [m.split(":")[0].split("(")[0].strip() for m in pytest_settings.get("markers", [])]
    for name in ("slow", "network"):
        assert name in markers, f"register the marker {name} under markers (registered: {markers})"
    strict = "--strict-markers" in options or "--strict" in options.split() or pytest_settings.get("strict_markers") or pytest_settings.get("strict")
    assert strict, "turn on --strict-markers in addopts"
    assert re.search(r"(^|\s)-m", options), "a plain pytest run should leave out the slow and network tests: put a -m expression in addopts"
    paths = pytest_settings.get("testpaths", "")
    assert "tests" in str(paths), f"testpaths should name the tests folder, but it is {paths!r}"
