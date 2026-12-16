"""Hidden tests for exercise A8B.1a, "One table instead of nine tests".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Words joined by hyphens', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_words_joined_by_hyphens():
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

    slugify = find("slugify", "slugs")
    for title, slug in [("Hello", "hello"), ("Hello World", "hello-world"), ("UPPER case", "upper-case"), ("Top 10 teas", "top-10-teas"), ("  Lots   of   spaces  ", "lots-of-spaces"), ("Tea & Biscuits!", "tea-biscuits")]:
        got = slugify(title)
        assert got == slug, f"slugify({title!r}) should be {slug!r}, but it was {got!r}"


@case('At most 30 characters', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_at_most_30_characters():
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

    slugify = find("slugify", "slugs")
    for title, slug in [("A very long title that keeps on going and going", "a-very-long-title-that-keeps"), ("abcde fghij klmno pqrst uvwxyz", "abcde-fghij-klmno-pqrst-uvwxyz"), ("abcde fghij klmno pqrst uvwxyzz", "abcde-fghij-klmno-pqrst")]:
        got = slugify(title)
        assert got == slug, f"slugify({title!r}) should be {slug!r} (at most 30 characters, cut at a hyphen), but it was {got!r}"


@case('Titles without letters or digits', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'hypothesis', 'requests', 'httpx'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_titles_without_letters_or_digits():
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

    slugify = find("slugify", "slugs")
    for title in ["", "!!! ???"]:
        try:
            got = slugify(title)
        except ValueError:
            continue
        raise AssertionError(f"slugify({title!r}) should raise ValueError, but it returned {got!r}")
