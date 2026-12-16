"""Hidden tests for exercise S2.3b, "Reports and alerts".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('The report', setup='import importlib.machinery, os, sys\nfrom unittest.mock import MagicMock\nclass Missing:\n    """Finds whatever nothing else finds: files of earlier steps, and packages this page doesn\'t have."""\n    def find_spec(self, name, path=None, target=None):\n        top = name.split(".")[0]\n        if top.startswith("_") or top in sys.stdlib_module_names:\n            return None\n        importlib.invalidate_caches()\n        real = importlib.machinery.PathFinder.find_spec(name, path)\n        return real or importlib.machinery.ModuleSpec(name, self, is_package=True)\n    def create_module(self, spec):\n        module = MagicMock()\n        module.__fake__ = True\n        return module\n    def exec_module(self, module):\n        pass\nbefore, missing, folder = set(sys.modules), Missing(), os.path.join(os.getcwd(), "src")\nsys.modules["solution"] = missing.create_module(None)  # dataclasses look their module up by name\nsys.meta_path.append(missing)\npaths = [p for p in sys.path if os.path.basename(p) != "src"]\nsys.path[:] = [folder, *paths]\nundo.append(lambda: sys.meta_path.remove(missing))\ndef forget():\n    """The learner\'s own modules: the next test starts without them."""\n    for name in set(sys.modules) - before:\n        if name.split(".")[0] not in sys.stdlib_module_names:\n            del sys.modules[name]\nundo.append(forget)\nundo.append(lambda: sys.path.__setitem__(slice(None), paths))\nimport urllib.error, urllib.request\nundo.append(lambda real=urllib.request.urlopen: setattr(urllib.request, "urlopen", real))\nsent = urllib.request.sent = []\nurllib.request.down = False\nclass Answer:\n    status = code = 200\n    def read(self, size=-1):\n        return b"ok"\n    def getcode(self):\n        return 200\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\n    def close(self):\n        pass\ndef urlopen(url, data=None, timeout=None, **more):\n    if urllib.request.down:\n        raise urllib.error.URLError("connection refused")\n    request = url if isinstance(url, urllib.request.Request) else urllib.request.Request(url, data)\n    sent.append((request.full_url, request.data or data, timeout))\n    return Answer()\nurllib.request.urlopen = urlopen\n')
def test_the_report():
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

    import dataclasses
    @dataclasses.dataclass(frozen=True)
    class Change:
        path: str
        kind: str
        attributes: tuple = ()
        def describe(self):
            return f"{self.kind} ({', '.join(self.attributes)}): {self.path}" if self.attributes else f"{self.kind}: {self.path}"
    CHANGES = [Change("/srv/etc/app.conf", "modified", ("mode", "sha256")), Change("/srv/www/new.html", "added"), Change("/srv/www/old.html", "removed")]

    render_report = pick("render_report", "report.py")
    text = render_report(CHANGES)
    assert isinstance(text, str), f"render_report should return the text of the report, but it returned {text!r}"
    for change in CHANGES:
        rows = [line for line in text.replace("<tr", "\n<tr").replace("<li", "\n<li").splitlines() if change.path in line]
        assert rows, f"the report doesn't mention {change.path}:\n{text}"
        for word in (change.kind, *change.attributes):
            assert any(word in row for row in rows), f"the row of {change.path} should say {word!r}, but it is: {rows[0]}"
    empty = render_report([])
    assert isinstance(empty, str) and empty.strip(), "without changes the report should still say something, but it is empty"


@case('The webhook', setup='import importlib.machinery, os, sys\nfrom unittest.mock import MagicMock\nclass Missing:\n    """Finds whatever nothing else finds: files of earlier steps, and packages this page doesn\'t have."""\n    def find_spec(self, name, path=None, target=None):\n        top = name.split(".")[0]\n        if top.startswith("_") or top in sys.stdlib_module_names:\n            return None\n        importlib.invalidate_caches()\n        real = importlib.machinery.PathFinder.find_spec(name, path)\n        return real or importlib.machinery.ModuleSpec(name, self, is_package=True)\n    def create_module(self, spec):\n        module = MagicMock()\n        module.__fake__ = True\n        return module\n    def exec_module(self, module):\n        pass\nbefore, missing, folder = set(sys.modules), Missing(), os.path.join(os.getcwd(), "src")\nsys.modules["solution"] = missing.create_module(None)  # dataclasses look their module up by name\nsys.meta_path.append(missing)\npaths = [p for p in sys.path if os.path.basename(p) != "src"]\nsys.path[:] = [folder, *paths]\nundo.append(lambda: sys.meta_path.remove(missing))\ndef forget():\n    """The learner\'s own modules: the next test starts without them."""\n    for name in set(sys.modules) - before:\n        if name.split(".")[0] not in sys.stdlib_module_names:\n            del sys.modules[name]\nundo.append(forget)\nundo.append(lambda: sys.path.__setitem__(slice(None), paths))\nimport urllib.error, urllib.request\nundo.append(lambda real=urllib.request.urlopen: setattr(urllib.request, "urlopen", real))\nsent = urllib.request.sent = []\nurllib.request.down = False\nclass Answer:\n    status = code = 200\n    def read(self, size=-1):\n        return b"ok"\n    def getcode(self):\n        return 200\n    def __enter__(self):\n        return self\n    def __exit__(self, *error):\n        pass\n    def close(self):\n        pass\ndef urlopen(url, data=None, timeout=None, **more):\n    if urllib.request.down:\n        raise urllib.error.URLError("connection refused")\n    request = url if isinstance(url, urllib.request.Request) else urllib.request.Request(url, data)\n    sent.append((request.full_url, request.data or data, timeout))\n    return Answer()\nurllib.request.urlopen = urlopen\n')
def test_the_webhook():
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

    import dataclasses
    @dataclasses.dataclass(frozen=True)
    class Change:
        path: str
        kind: str
        attributes: tuple = ()
        def describe(self):
            return f"{self.kind} ({', '.join(self.attributes)}): {self.path}" if self.attributes else f"{self.kind}: {self.path}"
    CHANGES = [Change("/srv/etc/app.conf", "modified", ("mode", "sha256")), Change("/srv/www/new.html", "added"), Change("/srv/www/old.html", "removed")]

    import json, urllib.request
    send_webhook = pick("send_webhook", "report.py")
    sent = urllib.request.sent
    got = send_webhook("https://hooks.example/x", CHANGES[:1])
    assert len(sent) == 1, f"send_webhook should post one message, but it sent {len(sent)}"
    url, body, timeout = sent[0]
    assert url == "https://hooks.example/x", f"the message went to {url}"
    assert body, "the message has no body: it should be a POST with JSON"
    assert "/srv/etc/app.conf" in json.dumps(json.loads(body)), f"the message should name the changed file, but it is {body!r}"
    assert timeout, "the request has no timeout, so a silent server would stop the program"
    assert got is True, f"send_webhook should return True when the message was delivered, but it returned {got!r}"
    urllib.request.down = True
    try:
        got = send_webhook("https://hooks.example/x", CHANGES[:1])
    except OSError as error:
        raise AssertionError(f"the server was down and send_webhook raised {type(error).__name__}: it should return False") from None
    assert got is False, f"the server was down, so send_webhook should return False, but it returned {got!r}"
