"""Hidden tests for exercise I2.2b, "Find duplicates".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Earlier reports, best first', setup='import importlib.machinery, os, sys\nfrom unittest.mock import MagicMock\nclass Missing:\n    """Finds whatever nothing else finds: files of earlier steps, and packages this page doesn\'t have."""\n    def find_spec(self, name, path=None, target=None):\n        top = name.split(".")[0]\n        if top.startswith("_") or top in sys.stdlib_module_names:\n            return None\n        importlib.invalidate_caches()\n        real = importlib.machinery.PathFinder.find_spec(name, path)\n        return real or importlib.machinery.ModuleSpec(name, self, is_package=True)\n    def create_module(self, spec):\n        module = MagicMock()\n        module.__fake__ = True\n        return module\n    def exec_module(self, module):\n        pass\nbefore, missing, folder = set(sys.modules), Missing(), os.path.join(os.getcwd(), "src")\nsys.modules["solution"] = missing.create_module(None)  # dataclasses look their module up by name\nsys.meta_path.append(missing)\npaths = [p for p in sys.path if os.path.basename(p) != "src"]\nsys.path[:] = [folder, *paths]\nundo.append(lambda: sys.meta_path.remove(missing))\ndef forget():\n    """The learner\'s own modules: the next test starts without them."""\n    for name in set(sys.modules) - before:\n        if name.split(".")[0] not in sys.stdlib_module_names:\n            del sys.modules[name]\nundo.append(forget)\nundo.append(lambda: sys.path.__setitem__(slice(None), paths))\n')
def test_earlier_reports_best_first():
    def pick(name, where):
        """The learner's function or class, from whichever of their files defines it."""
        import importlib, pathlib, re, sys
        parts = re.split(r"(?m)^#\s*-{2,}\s*([\w./-]+)\s*-{2,}\s*$", code)
        for file, text in zip(parts[1::2], parts[2::2]):
            if not file.endswith(".py") or not pathlib.Path(file).exists() or not re.search(rf"(?m)^(?:(?:async )?def|class) {name}\b|^{name}\s*[:=]", text):
                continue
            path = list(pathlib.PurePath(file).with_suffix("").parts)
            start = path.index("src") + 1 if "src" in path else 0
            if path[-1] == "__init__":
                path.pop()
            for other, module in list(sys.modules.items()):
                if other.split(".")[0] == path[start] and getattr(module, "__fake__", False):
                    del sys.modules[other]
            sys.path.insert(0, str(pathlib.Path(*path[:start]).resolve()))
            importlib.invalidate_caches()
            return getattr(importlib.import_module(".".join(path[start:])), name)
        if name in ns:
            return ns[name]
        raise AssertionError(f"Define {name} in {where} (the task names it)")

    def pick(name, where):
        """The learner's function or class, from whichever of their files defines it."""
        import importlib, pathlib, re, sys
        parts = re.split(r"(?m)^#\s*-{2,}\s*([\w./-]+)\s*-{2,}\s*$", code)
        for file, text in zip(parts[1::2], parts[2::2]):
            if not file.endswith(".py") or not pathlib.Path(file).exists() or not re.search(rf"(?m)^(?:(?:async )?def|class) {name}\b|^{name}\s*[:=]", text):
                continue
            path = list(pathlib.PurePath(file).with_suffix("").parts)
            start = path.index("src") + 1 if "src" in path else 0
            if path[-1] == "__init__":
                path.pop()
            for other, module in list(sys.modules.items()):
                if other.split(".")[0] == path[start] and getattr(module, "__fake__", False):
                    del sys.modules[other]
            sys.path.insert(0, str(pathlib.Path(*path[:start]).resolve()))
            importlib.invalidate_caches()
            return getattr(importlib.import_module(".".join(path[start:])), name)
        if name in ns:
            return ns[name]
        raise AssertionError(f"Define {name} in {where} (the task names it)")

    from types import SimpleNamespace
    def record(number, words, duplicate_of=None):
        return SimpleNamespace(number=number, title=words, text=words, full_text=f"{words}. {words}", created_at=f"2026-01-{number:02}T10:00:00Z", component=None, severity=None, duplicate_of=duplicate_of)
    class Index:
        """Scores two reports by the share of words that they have in common."""
        def __init__(self, records):
            self.records = list(records)
        def search(self, text, k=5, before=None, exclude=None):
            words = set(text.replace(".", "").lower().split())
            hits = []
            for r in self.records:
                theirs = set(r.full_text.replace(".", "").lower().split())
                if r.number != exclude and (before is None or r.created_at < before):
                    hits.append(SimpleNamespace(record=r, score=len(words & theirs) / len(words | theirs)))
            return sorted(hits, key=lambda h: -h.score)[:k]

    find_duplicates = pick("find_duplicates", "dupes.py")
    records = [record(1, "login page gives error"), record(2, "dark mode is lost"), record(3, "login page gives error 500"), record(4, "login page gives strange error 500 today"), record(5, "login page gives error 500")]
    found, flagged = find_duplicates(Index(records), records[3], 5, 0.5)
    got = [c.number for c in found]
    assert 4 not in got, f"report 4 was found as a duplicate of itself: {got}"
    assert 5 not in got, f"report 5 is newer than report 4, so it can't be its original, but it was found: {got}"
    assert got[:2] == [3, 1], f"report 3 is most like report 4, and report 1 comes next, but find_duplicates gave {got}"
    scores = [c.score for c in found]
    assert abs(scores[0] - 5 / 7) < 0.02, f"report 3 has a score of 0.71, but the candidate's score is {scores[0]!r}"
    found, _ = find_duplicates(Index(records), records[3], 1, 0.5)
    assert [c.number for c in found] == [3], f"with k=1 only the best candidate should come back, but there were {[c.number for c in found]}"


@case('The flag', setup='import importlib.machinery, os, sys\nfrom unittest.mock import MagicMock\nclass Missing:\n    """Finds whatever nothing else finds: files of earlier steps, and packages this page doesn\'t have."""\n    def find_spec(self, name, path=None, target=None):\n        top = name.split(".")[0]\n        if top.startswith("_") or top in sys.stdlib_module_names:\n            return None\n        importlib.invalidate_caches()\n        real = importlib.machinery.PathFinder.find_spec(name, path)\n        return real or importlib.machinery.ModuleSpec(name, self, is_package=True)\n    def create_module(self, spec):\n        module = MagicMock()\n        module.__fake__ = True\n        return module\n    def exec_module(self, module):\n        pass\nbefore, missing, folder = set(sys.modules), Missing(), os.path.join(os.getcwd(), "src")\nsys.modules["solution"] = missing.create_module(None)  # dataclasses look their module up by name\nsys.meta_path.append(missing)\npaths = [p for p in sys.path if os.path.basename(p) != "src"]\nsys.path[:] = [folder, *paths]\nundo.append(lambda: sys.meta_path.remove(missing))\ndef forget():\n    """The learner\'s own modules: the next test starts without them."""\n    for name in set(sys.modules) - before:\n        if name.split(".")[0] not in sys.stdlib_module_names:\n            del sys.modules[name]\nundo.append(forget)\nundo.append(lambda: sys.path.__setitem__(slice(None), paths))\n')
def test_the_flag():
    def pick(name, where):
        """The learner's function or class, from whichever of their files defines it."""
        import importlib, pathlib, re, sys
        parts = re.split(r"(?m)^#\s*-{2,}\s*([\w./-]+)\s*-{2,}\s*$", code)
        for file, text in zip(parts[1::2], parts[2::2]):
            if not file.endswith(".py") or not pathlib.Path(file).exists() or not re.search(rf"(?m)^(?:(?:async )?def|class) {name}\b|^{name}\s*[:=]", text):
                continue
            path = list(pathlib.PurePath(file).with_suffix("").parts)
            start = path.index("src") + 1 if "src" in path else 0
            if path[-1] == "__init__":
                path.pop()
            for other, module in list(sys.modules.items()):
                if other.split(".")[0] == path[start] and getattr(module, "__fake__", False):
                    del sys.modules[other]
            sys.path.insert(0, str(pathlib.Path(*path[:start]).resolve()))
            importlib.invalidate_caches()
            return getattr(importlib.import_module(".".join(path[start:])), name)
        if name in ns:
            return ns[name]
        raise AssertionError(f"Define {name} in {where} (the task names it)")

    def pick(name, where):
        """The learner's function or class, from whichever of their files defines it."""
        import importlib, pathlib, re, sys
        parts = re.split(r"(?m)^#\s*-{2,}\s*([\w./-]+)\s*-{2,}\s*$", code)
        for file, text in zip(parts[1::2], parts[2::2]):
            if not file.endswith(".py") or not pathlib.Path(file).exists() or not re.search(rf"(?m)^(?:(?:async )?def|class) {name}\b|^{name}\s*[:=]", text):
                continue
            path = list(pathlib.PurePath(file).with_suffix("").parts)
            start = path.index("src") + 1 if "src" in path else 0
            if path[-1] == "__init__":
                path.pop()
            for other, module in list(sys.modules.items()):
                if other.split(".")[0] == path[start] and getattr(module, "__fake__", False):
                    del sys.modules[other]
            sys.path.insert(0, str(pathlib.Path(*path[:start]).resolve()))
            importlib.invalidate_caches()
            return getattr(importlib.import_module(".".join(path[start:])), name)
        if name in ns:
            return ns[name]
        raise AssertionError(f"Define {name} in {where} (the task names it)")

    from types import SimpleNamespace
    def record(number, words, duplicate_of=None):
        return SimpleNamespace(number=number, title=words, text=words, full_text=f"{words}. {words}", created_at=f"2026-01-{number:02}T10:00:00Z", component=None, severity=None, duplicate_of=duplicate_of)
    class Index:
        """Scores two reports by the share of words that they have in common."""
        def __init__(self, records):
            self.records = list(records)
        def search(self, text, k=5, before=None, exclude=None):
            words = set(text.replace(".", "").lower().split())
            hits = []
            for r in self.records:
                theirs = set(r.full_text.replace(".", "").lower().split())
                if r.number != exclude and (before is None or r.created_at < before):
                    hits.append(SimpleNamespace(record=r, score=len(words & theirs) / len(words | theirs)))
            return sorted(hits, key=lambda h: -h.score)[:k]

    find_duplicates = pick("find_duplicates", "dupes.py")
    records = [record(1, "login page gives error"), record(2, "login page gives error 500")]
    for threshold, flag in [(0.5, True), (0.95, False)]:
        _, flagged = find_duplicates(Index(records), records[1], 5, threshold)
        assert bool(flagged) is flag, f"the best score is 0.8, so with a threshold of {threshold} the flag should be {flag}, but it is {flagged!r}"
    found, flagged = find_duplicates(Index(records), records[0], 5, 0.1)
    assert list(found) == [] and not flagged, f"the first report has no earlier ones, so there are no candidates and no flag, but find_duplicates gave {found} and {flagged!r}"
