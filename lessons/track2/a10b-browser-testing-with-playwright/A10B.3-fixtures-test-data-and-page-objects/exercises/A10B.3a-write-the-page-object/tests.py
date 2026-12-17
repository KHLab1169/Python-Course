"""Hidden tests for exercise A10B.3a, "Write the page object".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('open and sign', setup='import importlib.machinery, os, sys\nfrom unittest.mock import MagicMock\nclass Missing:\n    """Finds whatever nothing else finds: files of earlier steps, and packages this page doesn\'t have."""\n    def find_spec(self, name, path=None, target=None):\n        top = name.split(".")[0]\n        if top.startswith("_") or top in sys.stdlib_module_names:\n            return None\n        importlib.invalidate_caches()\n        real = importlib.machinery.PathFinder.find_spec(name, path)\n        return real or importlib.machinery.ModuleSpec(name, self, is_package=True)\n    def create_module(self, spec):\n        module = MagicMock()\n        module.__fake__ = True\n        return module\n    def exec_module(self, module):\n        pass\nbefore, missing, folder = set(sys.modules), Missing(), os.path.join(os.getcwd(), "src")\nsys.modules["solution"] = missing.create_module(None)  # dataclasses look their module up by name\nsys.meta_path.append(missing)\npaths = [p for p in sys.path if os.path.basename(p) != "src"]\nsys.path[:] = [folder, *paths]\nundo.append(lambda: sys.meta_path.remove(missing))\ndef forget():\n    """The learner\'s own modules: the next test starts without them."""\n    for name in set(sys.modules) - before:\n        if name.split(".")[0] not in sys.stdlib_module_names:\n            del sys.modules[name]\nundo.append(forget)\nundo.append(lambda: sys.path.__setitem__(slice(None), paths))\n')
def test_open_and_sign():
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

    GuestbookPage = pick("GuestbookPage", "guestbook_page.py")
    class Locator:
        def __init__(self, page, *how):
            self.page, self.how = page, " ".join(str(h) for h in how)
        def __getattr__(self, name):
            if name.startswith("_"):
                raise AttributeError(name)
            def call(*args, **options):
                if name in ("fill", "type", "press_sequentially", "click", "press", "check"):
                    self.page.done.append((name, self.how, *args))
                return Locator(self.page, self.how, *args, *options.values())
            return call
    class Page(Locator):
        def __init__(self):
            self.page, self.how, self.done, self.visited, self.made = self, "", [], [], []
        def goto(self, url, **options):
            self.visited.append(url)
        def __getattr__(self, name):
            if name.startswith("get_by") or name == "locator":
                def find(*args, **options):
                    self.made.append(" ".join(str(a) for a in [name, *args, *options.values()]))
                    return Locator(self, *args, *options.values())
                return find
            return super().__getattr__(name)
    page = Page()
    guestbook = GuestbookPage(page)

    guestbook.open()
    assert page.visited, "open() should go to the page with page.goto"
    guestbook.sign("Ada", "Lovely site")
    typed = [(how.lower(), args[0]) for action, how, *args in page.done if args]
    assert any("name" in how and text == "Ada" for how, text in typed), "sign('Ada', 'Lovely site') should fill Ada in the Name field"
    assert any("message" in how and text == "Lovely site" for how, text in typed), "sign('Ada', 'Lovely site') should fill Lovely site in the Message field"
    assert page.done[-1][0] in ("click", "press"), "After filling in both fields, sign() should click the button"


@case('Locators are made once', setup='import importlib.machinery, os, sys\nfrom unittest.mock import MagicMock\nclass Missing:\n    """Finds whatever nothing else finds: files of earlier steps, and packages this page doesn\'t have."""\n    def find_spec(self, name, path=None, target=None):\n        top = name.split(".")[0]\n        if top.startswith("_") or top in sys.stdlib_module_names:\n            return None\n        importlib.invalidate_caches()\n        real = importlib.machinery.PathFinder.find_spec(name, path)\n        return real or importlib.machinery.ModuleSpec(name, self, is_package=True)\n    def create_module(self, spec):\n        module = MagicMock()\n        module.__fake__ = True\n        return module\n    def exec_module(self, module):\n        pass\nbefore, missing, folder = set(sys.modules), Missing(), os.path.join(os.getcwd(), "src")\nsys.modules["solution"] = missing.create_module(None)  # dataclasses look their module up by name\nsys.meta_path.append(missing)\npaths = [p for p in sys.path if os.path.basename(p) != "src"]\nsys.path[:] = [folder, *paths]\nundo.append(lambda: sys.meta_path.remove(missing))\ndef forget():\n    """The learner\'s own modules: the next test starts without them."""\n    for name in set(sys.modules) - before:\n        if name.split(".")[0] not in sys.stdlib_module_names:\n            del sys.modules[name]\nundo.append(forget)\nundo.append(lambda: sys.path.__setitem__(slice(None), paths))\n')
def test_locators_are_made_once():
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

    GuestbookPage = pick("GuestbookPage", "guestbook_page.py")
    class Locator:
        def __init__(self, page, *how):
            self.page, self.how = page, " ".join(str(h) for h in how)
        def __getattr__(self, name):
            if name.startswith("_"):
                raise AttributeError(name)
            def call(*args, **options):
                if name in ("fill", "type", "press_sequentially", "click", "press", "check"):
                    self.page.done.append((name, self.how, *args))
                return Locator(self.page, self.how, *args, *options.values())
            return call
    class Page(Locator):
        def __init__(self):
            self.page, self.how, self.done, self.visited, self.made = self, "", [], [], []
        def goto(self, url, **options):
            self.visited.append(url)
        def __getattr__(self, name):
            if name.startswith("get_by") or name == "locator":
                def find(*args, **options):
                    self.made.append(" ".join(str(a) for a in [name, *args, *options.values()]))
                    return Locator(self, *args, *options.values())
                return find
            return super().__getattr__(name)
    page = Page()
    guestbook = GuestbookPage(page)

    guestbook.open()
    assert page.visited, "open() should go to the page with page.goto"
    guestbook.sign("Ada", "Lovely site")
    typed = [(how.lower(), args[0]) for action, how, *args in page.done if args]
    assert any("name" in how and text == "Ada" for how, text in typed), "sign('Ada', 'Lovely site') should fill Ada in the Name field"
    assert any("message" in how and text == "Lovely site" for how, text in typed), "sign('Ada', 'Lovely site') should fill Lovely site in the Message field"
    assert page.done[-1][0] in ("click", "press"), "After filling in both fields, sign() should click the button"

    made = len(page.made)
    assert made >= 5, f"__init__ makes {made} locators. The page object needs the Name and Message fields, the button, the count and the error alert"
    guestbook.sign("Ada", "Hi")
    assert len(page.made) == made, "sign() makes new locators: make each one once, in __init__"


@case('No assertions in the page object', setup='import importlib.machinery, os, sys\nfrom unittest.mock import MagicMock\nclass Missing:\n    """Finds whatever nothing else finds: files of earlier steps, and packages this page doesn\'t have."""\n    def find_spec(self, name, path=None, target=None):\n        top = name.split(".")[0]\n        if top.startswith("_") or top in sys.stdlib_module_names:\n            return None\n        importlib.invalidate_caches()\n        real = importlib.machinery.PathFinder.find_spec(name, path)\n        return real or importlib.machinery.ModuleSpec(name, self, is_package=True)\n    def create_module(self, spec):\n        module = MagicMock()\n        module.__fake__ = True\n        return module\n    def exec_module(self, module):\n        pass\nbefore, missing, folder = set(sys.modules), Missing(), os.path.join(os.getcwd(), "src")\nsys.modules["solution"] = missing.create_module(None)  # dataclasses look their module up by name\nsys.meta_path.append(missing)\npaths = [p for p in sys.path if os.path.basename(p) != "src"]\nsys.path[:] = [folder, *paths]\nundo.append(lambda: sys.meta_path.remove(missing))\ndef forget():\n    """The learner\'s own modules: the next test starts without them."""\n    for name in set(sys.modules) - before:\n        if name.split(".")[0] not in sys.stdlib_module_names:\n            del sys.modules[name]\nundo.append(forget)\nundo.append(lambda: sys.path.__setitem__(slice(None), paths))\n')
def test_no_assertions_in_the_page_object():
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

    import ast, re
    parts = re.split(r"(?m)^#\s*-{2,}\s*([\w./-]+)\s*-{2,}\s*$", code)
    found = [n for text in (parts[2::2] or [code]) for n in ast.walk(ast.parse(text)) if isinstance(n, ast.ClassDef) and n.name == "GuestbookPage"]
    assert found, "Define the class GuestbookPage"
    assert not any(isinstance(n, ast.Assert) or isinstance(n, ast.Name) and n.id == "expect" for n in ast.walk(found[0])), "GuestbookPage checks something itself: leave the assertions to the tests"
    assert re.search(r"def guestbook_page\(", code) or 'name="guestbook_page"' in code, "Add a fixture called guestbook_page"
