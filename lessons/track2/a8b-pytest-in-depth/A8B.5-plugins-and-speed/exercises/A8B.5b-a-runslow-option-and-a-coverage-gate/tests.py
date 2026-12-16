"""Hidden tests for exercise A8B.5b, "A --runslow option and a coverage gate".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Areas', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_areas():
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

    import math
    circle, rectangle, triangle = (find(name, "shapes") for name in ("circle", "rectangle", "triangle"))
    for name, got, expected in [("circle(2)", circle(2), 4 * math.pi), ("rectangle(3, 4)", rectangle(3, 4), 12), ("triangle(3, 4, 5)", triangle(3, 4, 5), 6), ("triangle(5, 5, 6)", triangle(5, 5, 6), 12)]:
        assert math.isclose(got, expected, rel_tol=1e-9), f"{name} should be about {expected:.6g}, but it was {got!r}"


@case('Negative sizes', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_negative_sizes():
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

    for name, sides in [("circle", (-1,)), ("rectangle", (-1, 2)), ("rectangle", (2, -1)), ("triangle", (-3, 4, 5))]:
        try:
            got = find(name, "shapes")(*sides)
        except ValueError:
            continue
        raise AssertionError(f"{name}{sides} should raise ValueError, because a side can't be negative, but it returned {got!r}".replace(",)", ")"))


@case('Impossible triangles', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_impossible_triangles():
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

    triangle = find("triangle", "shapes")
    for sides in [(1, 2, 10), (1, 10, 2), (10, 1, 2)]:
        try:
            got = triangle(*sides)
        except ValueError as error:
            assert "math domain" not in str(error) and "nonnegative" not in str(error), f"triangle{sides} failed inside math.sqrt: check the sides first, and raise ValueError with a message of your own"
            continue
        raise AssertionError(f"triangle{sides} should raise ValueError, because one side is longer than the other two together, but it returned {got!r}")


@case('The coverage gate', static=True, setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_the_coverage_gate():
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

    coverage = tool.get("coverage", {})
    assert "--cov" in options, "addopts should turn on pytest-cov with --cov=shapes"
    assert "--cov-branch" in options or coverage.get("run", {}).get("branch"), "measure branch coverage too: --cov-branch in addopts"
    limit = re.search(r"--cov-fail-under[= ](\d+)", options)
    limit = float(limit[1]) if limit else coverage.get("report", {}).get("fail_under", 0)
    assert limit >= 95, f"the run should fail below 95% coverage, but the limit is {limit:g}"
