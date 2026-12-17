"""Hidden tests for exercise S1.3b, "Alerts without noise".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('The cooldown', setup='import importlib.machinery, os, sys\nfrom unittest.mock import MagicMock\nclass Missing:\n    """Finds whatever nothing else finds: files of earlier steps, and packages this page doesn\'t have."""\n    def find_spec(self, name, path=None, target=None):\n        top = name.split(".")[0]\n        if top.startswith("_") or top in sys.stdlib_module_names:\n            return None\n        importlib.invalidate_caches()\n        real = importlib.machinery.PathFinder.find_spec(name, path)\n        return real or importlib.machinery.ModuleSpec(name, self, is_package=True)\n    def create_module(self, spec):\n        module = MagicMock()\n        module.__fake__ = True\n        return module\n    def exec_module(self, module):\n        pass\nbefore, missing, folder = set(sys.modules), Missing(), os.path.join(os.getcwd(), "src")\nsys.modules["solution"] = missing.create_module(None)  # dataclasses look their module up by name\nsys.meta_path.append(missing)\npaths = [p for p in sys.path if os.path.basename(p) != "src"]\nsys.path[:] = [folder, *paths]\nundo.append(lambda: sys.meta_path.remove(missing))\ndef forget():\n    """The learner\'s own modules: the next test starts without them."""\n    for name in set(sys.modules) - before:\n        if name.split(".")[0] not in sys.stdlib_module_names:\n            del sys.modules[name]\nundo.append(forget)\nundo.append(lambda: sys.path.__setitem__(slice(None), paths))\nDEFAULT = b"ok"\nimport io, urllib.error, urllib.request\nclass Reply(io.BytesIO):\n    status = code = 200\n    headers = {}\n    def getcode(self):\n        return 200\n    def info(self):\n        return self.headers\nPAGES = {}\nurllib.request.asked = []\ndef urlopen(url, data=None, timeout=None, **options):\n    address = getattr(url, "full_url", url)\n    urllib.request.asked.append((address, url, timeout))\n    answer = PAGES.get(address.rsplit("/", 1)[-1], DEFAULT)\n    if isinstance(answer, BaseException):\n        raise answer\n    return Reply(answer)\nundo.append(lambda real=urllib.request.urlopen: setattr(urllib.request, "urlopen", real))\nundo.append(lambda: delattr(urllib.request, "asked"))\nurllib.request.urlopen = urlopen\nPAGES.update({"down": urllib.error.URLError("connection refused")})\n')
def test_the_cooldown():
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

    import datetime, io, types
    AlertSink = pick("AlertSink", "alerts.py")
    def alert(second, rule="brute_force", ip="203.0.113.7"):
        return types.SimpleNamespace(rule=rule, ip=ip, detail="5 failed logins", time=datetime.datetime(2026, 11, 3, 21) + datetime.timedelta(seconds=second))

    sink = AlertSink(cooldown_seconds=600)
    got = [bool(capture(sink.handle, a)[0]) for a in (alert(0), alert(60), alert(61, rule="spraying"), alert(62, ip="203.0.113.8"), alert(700))]
    assert got == [True, False, True, True, True], f"The same rule and address after 60 seconds is a duplicate; another rule, another address, or 700 seconds later isn't. handle() returned {got}"


@case('The allowlist', setup='import importlib.machinery, os, sys\nfrom unittest.mock import MagicMock\nclass Missing:\n    """Finds whatever nothing else finds: files of earlier steps, and packages this page doesn\'t have."""\n    def find_spec(self, name, path=None, target=None):\n        top = name.split(".")[0]\n        if top.startswith("_") or top in sys.stdlib_module_names:\n            return None\n        importlib.invalidate_caches()\n        real = importlib.machinery.PathFinder.find_spec(name, path)\n        return real or importlib.machinery.ModuleSpec(name, self, is_package=True)\n    def create_module(self, spec):\n        module = MagicMock()\n        module.__fake__ = True\n        return module\n    def exec_module(self, module):\n        pass\nbefore, missing, folder = set(sys.modules), Missing(), os.path.join(os.getcwd(), "src")\nsys.modules["solution"] = missing.create_module(None)  # dataclasses look their module up by name\nsys.meta_path.append(missing)\npaths = [p for p in sys.path if os.path.basename(p) != "src"]\nsys.path[:] = [folder, *paths]\nundo.append(lambda: sys.meta_path.remove(missing))\ndef forget():\n    """The learner\'s own modules: the next test starts without them."""\n    for name in set(sys.modules) - before:\n        if name.split(".")[0] not in sys.stdlib_module_names:\n            del sys.modules[name]\nundo.append(forget)\nundo.append(lambda: sys.path.__setitem__(slice(None), paths))\nDEFAULT = b"ok"\nimport io, urllib.error, urllib.request\nclass Reply(io.BytesIO):\n    status = code = 200\n    headers = {}\n    def getcode(self):\n        return 200\n    def info(self):\n        return self.headers\nPAGES = {}\nurllib.request.asked = []\ndef urlopen(url, data=None, timeout=None, **options):\n    address = getattr(url, "full_url", url)\n    urllib.request.asked.append((address, url, timeout))\n    answer = PAGES.get(address.rsplit("/", 1)[-1], DEFAULT)\n    if isinstance(answer, BaseException):\n        raise answer\n    return Reply(answer)\nundo.append(lambda real=urllib.request.urlopen: setattr(urllib.request, "urlopen", real))\nundo.append(lambda: delattr(urllib.request, "asked"))\nurllib.request.urlopen = urlopen\nPAGES.update({"down": urllib.error.URLError("connection refused")})\n')
def test_the_allowlist():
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

    import datetime, io, types
    AlertSink = pick("AlertSink", "alerts.py")
    def alert(second, rule="brute_force", ip="203.0.113.7"):
        return types.SimpleNamespace(rule=rule, ip=ip, detail="5 failed logins", time=datetime.datetime(2026, 11, 3, 21) + datetime.timedelta(seconds=second))

    sink = AlertSink(allowlist=["192.0.2.0/24", "198.51.100.4"])
    got = [bool(capture(sink.handle, alert(0, ip=ip))[0]) for ip in ("192.0.2.10", "198.51.100.4", "203.0.113.7")]
    assert got == [False, False, True], f"192.0.2.10 and 198.51.100.4 are on the allowlist and 203.0.113.7 isn't. handle() returned {got}"


@case('The console', setup='import importlib.machinery, os, sys\nfrom unittest.mock import MagicMock\nclass Missing:\n    """Finds whatever nothing else finds: files of earlier steps, and packages this page doesn\'t have."""\n    def find_spec(self, name, path=None, target=None):\n        top = name.split(".")[0]\n        if top.startswith("_") or top in sys.stdlib_module_names:\n            return None\n        importlib.invalidate_caches()\n        real = importlib.machinery.PathFinder.find_spec(name, path)\n        return real or importlib.machinery.ModuleSpec(name, self, is_package=True)\n    def create_module(self, spec):\n        module = MagicMock()\n        module.__fake__ = True\n        return module\n    def exec_module(self, module):\n        pass\nbefore, missing, folder = set(sys.modules), Missing(), os.path.join(os.getcwd(), "src")\nsys.modules["solution"] = missing.create_module(None)  # dataclasses look their module up by name\nsys.meta_path.append(missing)\npaths = [p for p in sys.path if os.path.basename(p) != "src"]\nsys.path[:] = [folder, *paths]\nundo.append(lambda: sys.meta_path.remove(missing))\ndef forget():\n    """The learner\'s own modules: the next test starts without them."""\n    for name in set(sys.modules) - before:\n        if name.split(".")[0] not in sys.stdlib_module_names:\n            del sys.modules[name]\nundo.append(forget)\nundo.append(lambda: sys.path.__setitem__(slice(None), paths))\nDEFAULT = b"ok"\nimport io, urllib.error, urllib.request\nclass Reply(io.BytesIO):\n    status = code = 200\n    headers = {}\n    def getcode(self):\n        return 200\n    def info(self):\n        return self.headers\nPAGES = {}\nurllib.request.asked = []\ndef urlopen(url, data=None, timeout=None, **options):\n    address = getattr(url, "full_url", url)\n    urllib.request.asked.append((address, url, timeout))\n    answer = PAGES.get(address.rsplit("/", 1)[-1], DEFAULT)\n    if isinstance(answer, BaseException):\n        raise answer\n    return Reply(answer)\nundo.append(lambda real=urllib.request.urlopen: setattr(urllib.request, "urlopen", real))\nundo.append(lambda: delattr(urllib.request, "asked"))\nurllib.request.urlopen = urlopen\nPAGES.update({"down": urllib.error.URLError("connection refused")})\n')
def test_the_console():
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

    import datetime, io, types
    AlertSink = pick("AlertSink", "alerts.py")
    def alert(second, rule="brute_force", ip="203.0.113.7"):
        return types.SimpleNamespace(rule=rule, ip=ip, detail="5 failed logins", time=datetime.datetime(2026, 11, 3, 21) + datetime.timedelta(seconds=second))

    printed = capture(lambda: AlertSink().handle(alert(0)))[1]
    assert "brute_force" in printed and "203.0.113.7" in printed, f"Print the rule and the address of an alert. The output was {printed!r}"


@case('The webhook', setup='import importlib.machinery, os, sys\nfrom unittest.mock import MagicMock\nclass Missing:\n    """Finds whatever nothing else finds: files of earlier steps, and packages this page doesn\'t have."""\n    def find_spec(self, name, path=None, target=None):\n        top = name.split(".")[0]\n        if top.startswith("_") or top in sys.stdlib_module_names:\n            return None\n        importlib.invalidate_caches()\n        real = importlib.machinery.PathFinder.find_spec(name, path)\n        return real or importlib.machinery.ModuleSpec(name, self, is_package=True)\n    def create_module(self, spec):\n        module = MagicMock()\n        module.__fake__ = True\n        return module\n    def exec_module(self, module):\n        pass\nbefore, missing, folder = set(sys.modules), Missing(), os.path.join(os.getcwd(), "src")\nsys.modules["solution"] = missing.create_module(None)  # dataclasses look their module up by name\nsys.meta_path.append(missing)\npaths = [p for p in sys.path if os.path.basename(p) != "src"]\nsys.path[:] = [folder, *paths]\nundo.append(lambda: sys.meta_path.remove(missing))\ndef forget():\n    """The learner\'s own modules: the next test starts without them."""\n    for name in set(sys.modules) - before:\n        if name.split(".")[0] not in sys.stdlib_module_names:\n            del sys.modules[name]\nundo.append(forget)\nundo.append(lambda: sys.path.__setitem__(slice(None), paths))\nDEFAULT = b"ok"\nimport io, urllib.error, urllib.request\nclass Reply(io.BytesIO):\n    status = code = 200\n    headers = {}\n    def getcode(self):\n        return 200\n    def info(self):\n        return self.headers\nPAGES = {}\nurllib.request.asked = []\ndef urlopen(url, data=None, timeout=None, **options):\n    address = getattr(url, "full_url", url)\n    urllib.request.asked.append((address, url, timeout))\n    answer = PAGES.get(address.rsplit("/", 1)[-1], DEFAULT)\n    if isinstance(answer, BaseException):\n        raise answer\n    return Reply(answer)\nundo.append(lambda real=urllib.request.urlopen: setattr(urllib.request, "urlopen", real))\nundo.append(lambda: delattr(urllib.request, "asked"))\nurllib.request.urlopen = urlopen\nPAGES.update({"down": urllib.error.URLError("connection refused")})\n')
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

    import datetime, io, types
    AlertSink = pick("AlertSink", "alerts.py")
    def alert(second, rule="brute_force", ip="203.0.113.7"):
        return types.SimpleNamespace(rule=rule, ip=ip, detail="5 failed logins", time=datetime.datetime(2026, 11, 3, 21) + datetime.timedelta(seconds=second))

    import json, urllib.request
    capture(lambda: AlertSink(webhook_url="https://hooks.example/ok").handle(alert(0)))
    assert urllib.request.asked, "With a webhook_url, send the alert there with urllib.request.urlopen"
    address, request, timeout = urllib.request.asked[-1]
    body = json.loads(request.data)
    assert address == "https://hooks.example/ok" and "203.0.113.7" in str(body.get("text") or body.get("content")), f"Send JSON with the message in text (Slack) or content (Discord). The body was {body}"
    got = capture(lambda: AlertSink(webhook_url="https://hooks.example/down").handle(alert(0)))[0]
    assert got, "The webhook is down, but the alert was still shown in the console: handle() should return True"
