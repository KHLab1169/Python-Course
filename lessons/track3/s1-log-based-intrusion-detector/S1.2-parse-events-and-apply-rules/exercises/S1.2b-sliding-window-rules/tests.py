"""Hidden tests for exercise S1.2b, "Sliding-window rules".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Repeated failures', setup='import importlib.machinery, os, sys\nfrom unittest.mock import MagicMock\nclass Missing:\n    """Finds whatever nothing else finds: files of earlier steps, and packages this page doesn\'t have."""\n    def find_spec(self, name, path=None, target=None):\n        top = name.split(".")[0]\n        if top.startswith("_") or top in sys.stdlib_module_names:\n            return None\n        importlib.invalidate_caches()\n        real = importlib.machinery.PathFinder.find_spec(name, path)\n        return real or importlib.machinery.ModuleSpec(name, self, is_package=True)\n    def create_module(self, spec):\n        module = MagicMock()\n        module.__fake__ = True\n        return module\n    def exec_module(self, module):\n        pass\nbefore, missing, folder = set(sys.modules), Missing(), os.path.join(os.getcwd(), "src")\nsys.modules["solution"] = missing.create_module(None)  # dataclasses look their module up by name\nsys.meta_path.append(missing)\npaths = [p for p in sys.path if os.path.basename(p) != "src"]\nsys.path[:] = [folder, *paths]\nundo.append(lambda: sys.meta_path.remove(missing))\ndef forget():\n    """The learner\'s own modules: the next test starts without them."""\n    for name in set(sys.modules) - before:\n        if name.split(".")[0] not in sys.stdlib_module_names:\n            del sys.modules[name]\nundo.append(forget)\nundo.append(lambda: sys.path.__setitem__(slice(None), paths))\n')
def test_repeated_failures():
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

    import datetime, pathlib, types
    RuleEngine, Config = pick("RuleEngine", "rules.py"), pick("Config", "rules.py")
    pathlib.Path("test.toml").write_text("""[brute_force]
    max_failures = 3
    window_seconds = 60
    [spraying]
    max_users = 3
    window_seconds = 300
    [error_burst]
    max_errors = 4
    window_seconds = 60
    statuses = [404]
    """)
    def event(second, kind="ssh_failed", user="root", ip="203.0.113.7", status=None):
        return types.SimpleNamespace(time=datetime.datetime(2026, 11, 3, 21) + datetime.timedelta(seconds=second), ip=ip, kind=kind, user=user, path="/x", status=status)
    def alerts(events):
        return [(a.rule, a.ip) for a in RuleEngine(Config.from_toml("test.toml")).run(events)]

    got = alerts([event(s) for s in range(0, 50, 5)])
    assert got == [("brute_force", "203.0.113.7")], f"10 failures in 50 seconds, with a limit of 3, should alert once. The alerts are {got}"
    assert alerts([event(0), event(1)]) == [], "2 failures, with a limit of 3, shouldn't alert"


@case('The window slides', setup='import importlib.machinery, os, sys\nfrom unittest.mock import MagicMock\nclass Missing:\n    """Finds whatever nothing else finds: files of earlier steps, and packages this page doesn\'t have."""\n    def find_spec(self, name, path=None, target=None):\n        top = name.split(".")[0]\n        if top.startswith("_") or top in sys.stdlib_module_names:\n            return None\n        importlib.invalidate_caches()\n        real = importlib.machinery.PathFinder.find_spec(name, path)\n        return real or importlib.machinery.ModuleSpec(name, self, is_package=True)\n    def create_module(self, spec):\n        module = MagicMock()\n        module.__fake__ = True\n        return module\n    def exec_module(self, module):\n        pass\nbefore, missing, folder = set(sys.modules), Missing(), os.path.join(os.getcwd(), "src")\nsys.modules["solution"] = missing.create_module(None)  # dataclasses look their module up by name\nsys.meta_path.append(missing)\npaths = [p for p in sys.path if os.path.basename(p) != "src"]\nsys.path[:] = [folder, *paths]\nundo.append(lambda: sys.meta_path.remove(missing))\ndef forget():\n    """The learner\'s own modules: the next test starts without them."""\n    for name in set(sys.modules) - before:\n        if name.split(".")[0] not in sys.stdlib_module_names:\n            del sys.modules[name]\nundo.append(forget)\nundo.append(lambda: sys.path.__setitem__(slice(None), paths))\n')
def test_the_window_slides():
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

    import datetime, pathlib, types
    RuleEngine, Config = pick("RuleEngine", "rules.py"), pick("Config", "rules.py")
    pathlib.Path("test.toml").write_text("""[brute_force]
    max_failures = 3
    window_seconds = 60
    [spraying]
    max_users = 3
    window_seconds = 300
    [error_burst]
    max_errors = 4
    window_seconds = 60
    statuses = [404]
    """)
    def event(second, kind="ssh_failed", user="root", ip="203.0.113.7", status=None):
        return types.SimpleNamespace(time=datetime.datetime(2026, 11, 3, 21) + datetime.timedelta(seconds=second), ip=ip, kind=kind, user=user, path="/x", status=status)
    def alerts(events):
        return [(a.rule, a.ip) for a in RuleEngine(Config.from_toml("test.toml")).run(events)]

    assert alerts([event(s) for s in range(0, 600, 61)]) == [], "Failures 61 seconds apart never add up in a window of 60 seconds"
    assert alerts([event(0, ip="192.0.2.1"), event(1, ip="192.0.2.2"), event(2, ip="192.0.2.3")]) == [], "Count each address separately"


@case('Many usernames', setup='import importlib.machinery, os, sys\nfrom unittest.mock import MagicMock\nclass Missing:\n    """Finds whatever nothing else finds: files of earlier steps, and packages this page doesn\'t have."""\n    def find_spec(self, name, path=None, target=None):\n        top = name.split(".")[0]\n        if top.startswith("_") or top in sys.stdlib_module_names:\n            return None\n        importlib.invalidate_caches()\n        real = importlib.machinery.PathFinder.find_spec(name, path)\n        return real or importlib.machinery.ModuleSpec(name, self, is_package=True)\n    def create_module(self, spec):\n        module = MagicMock()\n        module.__fake__ = True\n        return module\n    def exec_module(self, module):\n        pass\nbefore, missing, folder = set(sys.modules), Missing(), os.path.join(os.getcwd(), "src")\nsys.modules["solution"] = missing.create_module(None)  # dataclasses look their module up by name\nsys.meta_path.append(missing)\npaths = [p for p in sys.path if os.path.basename(p) != "src"]\nsys.path[:] = [folder, *paths]\nundo.append(lambda: sys.meta_path.remove(missing))\ndef forget():\n    """The learner\'s own modules: the next test starts without them."""\n    for name in set(sys.modules) - before:\n        if name.split(".")[0] not in sys.stdlib_module_names:\n            del sys.modules[name]\nundo.append(forget)\nundo.append(lambda: sys.path.__setitem__(slice(None), paths))\n')
def test_many_usernames():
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

    import datetime, pathlib, types
    RuleEngine, Config = pick("RuleEngine", "rules.py"), pick("Config", "rules.py")
    pathlib.Path("test.toml").write_text("""[brute_force]
    max_failures = 3
    window_seconds = 60
    [spraying]
    max_users = 3
    window_seconds = 300
    [error_burst]
    max_errors = 4
    window_seconds = 60
    statuses = [404]
    """)
    def event(second, kind="ssh_failed", user="root", ip="203.0.113.7", status=None):
        return types.SimpleNamespace(time=datetime.datetime(2026, 11, 3, 21) + datetime.timedelta(seconds=second), ip=ip, kind=kind, user=user, path="/x", status=status)
    def alerts(events):
        return [(a.rule, a.ip) for a in RuleEngine(Config.from_toml("test.toml")).run(events)]

    got = alerts([event(i * 90, user=u) for i, u in enumerate(["a", "b", "a", "c", "d"])])
    assert got == [("spraying", "203.0.113.7")], f"3 usernames within 300 seconds, with a limit of 3, should alert once. The alerts are {got}"
    assert alerts([event(i * 90, user=u) for i, u in enumerate(["a", "b", "a", "b"])]) == [], "The same 2 usernames again and again are still 2 usernames"


@case('Error bursts', setup='import importlib.machinery, os, sys\nfrom unittest.mock import MagicMock\nclass Missing:\n    """Finds whatever nothing else finds: files of earlier steps, and packages this page doesn\'t have."""\n    def find_spec(self, name, path=None, target=None):\n        top = name.split(".")[0]\n        if top.startswith("_") or top in sys.stdlib_module_names:\n            return None\n        importlib.invalidate_caches()\n        real = importlib.machinery.PathFinder.find_spec(name, path)\n        return real or importlib.machinery.ModuleSpec(name, self, is_package=True)\n    def create_module(self, spec):\n        module = MagicMock()\n        module.__fake__ = True\n        return module\n    def exec_module(self, module):\n        pass\nbefore, missing, folder = set(sys.modules), Missing(), os.path.join(os.getcwd(), "src")\nsys.modules["solution"] = missing.create_module(None)  # dataclasses look their module up by name\nsys.meta_path.append(missing)\npaths = [p for p in sys.path if os.path.basename(p) != "src"]\nsys.path[:] = [folder, *paths]\nundo.append(lambda: sys.meta_path.remove(missing))\ndef forget():\n    """The learner\'s own modules: the next test starts without them."""\n    for name in set(sys.modules) - before:\n        if name.split(".")[0] not in sys.stdlib_module_names:\n            del sys.modules[name]\nundo.append(forget)\nundo.append(lambda: sys.path.__setitem__(slice(None), paths))\n')
def test_error_bursts():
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

    import datetime, pathlib, types
    RuleEngine, Config = pick("RuleEngine", "rules.py"), pick("Config", "rules.py")
    pathlib.Path("test.toml").write_text("""[brute_force]
    max_failures = 3
    window_seconds = 60
    [spraying]
    max_users = 3
    window_seconds = 300
    [error_burst]
    max_errors = 4
    window_seconds = 60
    statuses = [404]
    """)
    def event(second, kind="ssh_failed", user="root", ip="203.0.113.7", status=None):
        return types.SimpleNamespace(time=datetime.datetime(2026, 11, 3, 21) + datetime.timedelta(seconds=second), ip=ip, kind=kind, user=user, path="/x", status=status)
    def alerts(events):
        return [(a.rule, a.ip) for a in RuleEngine(Config.from_toml("test.toml")).run(events)]

    got = alerts([event(i, kind="http", status=404) for i in range(6)])
    assert got == [("error_burst", "203.0.113.7")], f"6 times status 404 in 6 seconds, with a limit of 4, should alert once. The alerts are {got}"
    assert alerts([event(i, kind="http", status=200) for i in range(6)]) == [], "Status 200 isn't an error"
