"""Hidden tests for exercise I2.1a, "Fetch issues".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Every page', setup='import importlib.machinery, os, sys\nfrom unittest.mock import MagicMock\nclass Missing:\n    """Finds whatever nothing else finds: files of earlier steps, and packages this page doesn\'t have."""\n    def find_spec(self, name, path=None, target=None):\n        top = name.split(".")[0]\n        if top.startswith("_") or top in sys.stdlib_module_names:\n            return None\n        importlib.invalidate_caches()\n        real = importlib.machinery.PathFinder.find_spec(name, path)\n        return real or importlib.machinery.ModuleSpec(name, self, is_package=True)\n    def create_module(self, spec):\n        module = MagicMock()\n        module.__fake__ = True\n        return module\n    def exec_module(self, module):\n        pass\nbefore, missing, folder = set(sys.modules), Missing(), os.path.join(os.getcwd(), "src")\nsys.modules["solution"] = missing.create_module(None)  # dataclasses look their module up by name\nsys.meta_path.append(missing)\npaths = [p for p in sys.path if os.path.basename(p) != "src"]\nsys.path[:] = [folder, *paths]\nundo.append(lambda: sys.meta_path.remove(missing))\ndef forget():\n    """The learner\'s own modules: the next test starts without them."""\n    for name in set(sys.modules) - before:\n        if name.split(".")[0] not in sys.stdlib_module_names:\n            del sys.modules[name]\nundo.append(forget)\nundo.append(lambda: sys.path.__setitem__(slice(None), paths))\n')
def test_every_page():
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

    import urllib.parse
    class Headers(dict):
        def get(self, name, default=None):
            return super().get(name.lower(), default)
        def __getitem__(self, name):
            return super().__getitem__(name.lower())
        def __contains__(self, name):
            return super().__contains__(name.lower())
    class Answer:
        status_code, is_success = 200, True
        def __init__(self, items, following):
            self.items = items
            self.headers = Headers({"link": f'<https://api.github.com/repositories/7/issues?state=closed&page=1>; rel="prev", <{following}>; rel="next"'} if following else {})
            self.links = {"next": {"url": following, "rel": "next"}} if following else {}
        def json(self):
            return self.items
        def raise_for_status(self):
            return self
    class GitHub:
        """Stands in for an httpx.Client that talks to GitHub: three pages of issues."""
        def __init__(self):
            self.asked, self.states = [], []
        def get(self, url, params=None, **more):
            address, _, query = str(url).partition("?")
            options = {**dict(urllib.parse.parse_qsl(query)), **{k: str(v) for k, v in (params or {}).items()}}
            page = int(options.get("page", 1))
            self.asked.append(page)
            self.states.append(options.get("state"))
            if page > 3:
                return Answer([], None)
            items = [{"number": page * 10 + i, "title": f"issue {page}{i}", "body": None, "state": "closed", "created_at": "2026-01-03T10:00:00Z", "labels": [{"name": "ui"}]} for i in range(3)]
            items[1]["pull_request"] = {"url": "https://api.github.com/pulls/1"}
            return Answer(items, f"https://api.github.com/repositories/7/issues?state=closed&page={page + 1}" if page < 3 else None)
    fetch_issues = pick("fetch_issues", "fetch.py")
    github = GitHub()

    got = [i["number"] for i in fetch_issues("owner/name", github)]
    assert github.asked[:1] == [1], f"the first request should be for the first page, but the pages asked for were {github.asked}"
    assert set(github.states) == {"closed"}, f"every request should ask for closed issues (state=closed), but the states were {github.states}"
    absent = [page for page in (1, 2, 3) if page * 10 not in got]
    assert not absent, f"the repository has three pages, linked with rel=next, but nothing came from page {absent}"
    assert len(got) == len(set(got)), f"some issues came twice: {got}"


@case('No pull requests', setup='import importlib.machinery, os, sys\nfrom unittest.mock import MagicMock\nclass Missing:\n    """Finds whatever nothing else finds: files of earlier steps, and packages this page doesn\'t have."""\n    def find_spec(self, name, path=None, target=None):\n        top = name.split(".")[0]\n        if top.startswith("_") or top in sys.stdlib_module_names:\n            return None\n        importlib.invalidate_caches()\n        real = importlib.machinery.PathFinder.find_spec(name, path)\n        return real or importlib.machinery.ModuleSpec(name, self, is_package=True)\n    def create_module(self, spec):\n        module = MagicMock()\n        module.__fake__ = True\n        return module\n    def exec_module(self, module):\n        pass\nbefore, missing, folder = set(sys.modules), Missing(), os.path.join(os.getcwd(), "src")\nsys.modules["solution"] = missing.create_module(None)  # dataclasses look their module up by name\nsys.meta_path.append(missing)\npaths = [p for p in sys.path if os.path.basename(p) != "src"]\nsys.path[:] = [folder, *paths]\nundo.append(lambda: sys.meta_path.remove(missing))\ndef forget():\n    """The learner\'s own modules: the next test starts without them."""\n    for name in set(sys.modules) - before:\n        if name.split(".")[0] not in sys.stdlib_module_names:\n            del sys.modules[name]\nundo.append(forget)\nundo.append(lambda: sys.path.__setitem__(slice(None), paths))\n')
def test_no_pull_requests():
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

    import urllib.parse
    class Headers(dict):
        def get(self, name, default=None):
            return super().get(name.lower(), default)
        def __getitem__(self, name):
            return super().__getitem__(name.lower())
        def __contains__(self, name):
            return super().__contains__(name.lower())
    class Answer:
        status_code, is_success = 200, True
        def __init__(self, items, following):
            self.items = items
            self.headers = Headers({"link": f'<https://api.github.com/repositories/7/issues?state=closed&page=1>; rel="prev", <{following}>; rel="next"'} if following else {})
            self.links = {"next": {"url": following, "rel": "next"}} if following else {}
        def json(self):
            return self.items
        def raise_for_status(self):
            return self
    class GitHub:
        """Stands in for an httpx.Client that talks to GitHub: three pages of issues."""
        def __init__(self):
            self.asked, self.states = [], []
        def get(self, url, params=None, **more):
            address, _, query = str(url).partition("?")
            options = {**dict(urllib.parse.parse_qsl(query)), **{k: str(v) for k, v in (params or {}).items()}}
            page = int(options.get("page", 1))
            self.asked.append(page)
            self.states.append(options.get("state"))
            if page > 3:
                return Answer([], None)
            items = [{"number": page * 10 + i, "title": f"issue {page}{i}", "body": None, "state": "closed", "created_at": "2026-01-03T10:00:00Z", "labels": [{"name": "ui"}]} for i in range(3)]
            items[1]["pull_request"] = {"url": "https://api.github.com/pulls/1"}
            return Answer(items, f"https://api.github.com/repositories/7/issues?state=closed&page={page + 1}" if page < 3 else None)
    fetch_issues = pick("fetch_issues", "fetch.py")
    github = GitHub()

    got = [i["number"] for i in fetch_issues("owner/name", github)]
    wrong = [n for n in got if n % 10 == 1]
    assert not wrong, f"GitHub lists pull requests as issues too, with a pull_request key. These should be left out: {wrong}"
    assert got == [10, 12, 20, 22, 30, 32], f"the six real issues are 10, 12, 20, 22, 30 and 32, but fetch_issues gave {got}"


@case('The page limit', setup='import importlib.machinery, os, sys\nfrom unittest.mock import MagicMock\nclass Missing:\n    """Finds whatever nothing else finds: files of earlier steps, and packages this page doesn\'t have."""\n    def find_spec(self, name, path=None, target=None):\n        top = name.split(".")[0]\n        if top.startswith("_") or top in sys.stdlib_module_names:\n            return None\n        importlib.invalidate_caches()\n        real = importlib.machinery.PathFinder.find_spec(name, path)\n        return real or importlib.machinery.ModuleSpec(name, self, is_package=True)\n    def create_module(self, spec):\n        module = MagicMock()\n        module.__fake__ = True\n        return module\n    def exec_module(self, module):\n        pass\nbefore, missing, folder = set(sys.modules), Missing(), os.path.join(os.getcwd(), "src")\nsys.modules["solution"] = missing.create_module(None)  # dataclasses look their module up by name\nsys.meta_path.append(missing)\npaths = [p for p in sys.path if os.path.basename(p) != "src"]\nsys.path[:] = [folder, *paths]\nundo.append(lambda: sys.meta_path.remove(missing))\ndef forget():\n    """The learner\'s own modules: the next test starts without them."""\n    for name in set(sys.modules) - before:\n        if name.split(".")[0] not in sys.stdlib_module_names:\n            del sys.modules[name]\nundo.append(forget)\nundo.append(lambda: sys.path.__setitem__(slice(None), paths))\n')
def test_the_page_limit():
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

    import urllib.parse
    class Headers(dict):
        def get(self, name, default=None):
            return super().get(name.lower(), default)
        def __getitem__(self, name):
            return super().__getitem__(name.lower())
        def __contains__(self, name):
            return super().__contains__(name.lower())
    class Answer:
        status_code, is_success = 200, True
        def __init__(self, items, following):
            self.items = items
            self.headers = Headers({"link": f'<https://api.github.com/repositories/7/issues?state=closed&page=1>; rel="prev", <{following}>; rel="next"'} if following else {})
            self.links = {"next": {"url": following, "rel": "next"}} if following else {}
        def json(self):
            return self.items
        def raise_for_status(self):
            return self
    class GitHub:
        """Stands in for an httpx.Client that talks to GitHub: three pages of issues."""
        def __init__(self):
            self.asked, self.states = [], []
        def get(self, url, params=None, **more):
            address, _, query = str(url).partition("?")
            options = {**dict(urllib.parse.parse_qsl(query)), **{k: str(v) for k, v in (params or {}).items()}}
            page = int(options.get("page", 1))
            self.asked.append(page)
            self.states.append(options.get("state"))
            if page > 3:
                return Answer([], None)
            items = [{"number": page * 10 + i, "title": f"issue {page}{i}", "body": None, "state": "closed", "created_at": "2026-01-03T10:00:00Z", "labels": [{"name": "ui"}]} for i in range(3)]
            items[1]["pull_request"] = {"url": "https://api.github.com/pulls/1"}
            return Answer(items, f"https://api.github.com/repositories/7/issues?state=closed&page={page + 1}" if page < 3 else None)
    fetch_issues = pick("fetch_issues", "fetch.py")
    github = GitHub()

    got = [i["number"] for i in fetch_issues("owner/name", github, max_pages=2)]
    assert got == [10, 12, 20, 22], f"with max_pages=2 only the issues of two pages should come back, but fetch_issues gave {got}"
    assert len(github.asked) == 2, f"with max_pages=2 there should be two requests, but there were {len(github.asked)}"
