"""Hidden tests for exercise S1.3a, "Follow the file".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('New lines only', setup='import importlib.machinery, os, sys\nfrom unittest.mock import MagicMock\nclass Missing:\n    """Finds whatever nothing else finds: files of earlier steps, and packages this page doesn\'t have."""\n    def find_spec(self, name, path=None, target=None):\n        top = name.split(".")[0]\n        if top.startswith("_") or top in sys.stdlib_module_names:\n            return None\n        importlib.invalidate_caches()\n        real = importlib.machinery.PathFinder.find_spec(name, path)\n        return real or importlib.machinery.ModuleSpec(name, self, is_package=True)\n    def create_module(self, spec):\n        module = MagicMock()\n        module.__fake__ = True\n        return module\n    def exec_module(self, module):\n        pass\nbefore, missing, folder = set(sys.modules), Missing(), os.path.join(os.getcwd(), "src")\nsys.modules["solution"] = missing.create_module(None)  # dataclasses look their module up by name\nsys.meta_path.append(missing)\npaths = [p for p in sys.path if os.path.basename(p) != "src"]\nsys.path[:] = [folder, *paths]\nundo.append(lambda: sys.meta_path.remove(missing))\ndef forget():\n    """The learner\'s own modules: the next test starts without them."""\n    for name in set(sys.modules) - before:\n        if name.split(".")[0] not in sys.stdlib_module_names:\n            del sys.modules[name]\nundo.append(forget)\nundo.append(lambda: sys.path.__setitem__(slice(None), paths))\nimport threading, time\nclass Done(BaseException):\n    pass\nclass Story:\n    def __init__(self):\n        self.steps, self.idle = [], 0\n    def pause(self, *rest, **more):\n        if self.steps:\n            self.steps.pop(0)()\n        else:\n            self.idle += 1\n            if self.idle > 20:\n                raise Done()\n        return False\nstory = Story()\nreal_wait = threading.Event.wait\nundo.append(lambda: setattr(threading.Event, "wait", real_wait))\ntime.sleep = story.pause\nthreading.Event.wait = lambda self, timeout=None: story.pause() or self.is_set()\ntime.story, time.Done = story, Done\n')
def test_new_lines_only():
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

    import os, pathlib, time
    follow = pick("follow", "follow.py")
    log = pathlib.Path("app.log")
    def append(text):
        with open(log, "a") as file:
            file.write(text)
    def replace(text):
        """Rotation: the old file gets another name and a new file takes its place."""
        os.rename(log, "app.log.1")
        append(text)
    def shorten(text):
        with open(log, "w") as file:
            file.write(text)
    def watch(*steps):
        """The lines that follow yields while these things happen to the file, one at every pause."""
        time.story.steps, time.story.idle, lines = list(steps), 0, []
        source = follow(log, poll=0.01)
        try:
            for line in source:
                lines.append(line.rstrip("\r\n"))
                assert len(lines) < 50, f"follow yields the same lines again and again: {lines[:8]}"
        except time.Done:
            pass
        return lines

    append("old line\n")
    got = watch(lambda: append("one\n"), lambda: append("two\nthree\n"))
    assert "old line" not in got, f"follow should start at the end of the file, like tail -F, but it also gave the old line: {got}"
    assert got == ["one", "two", "three"], f"the lines one, two and three were added, but follow gave {got}"


@case('Half a line waits', setup='import importlib.machinery, os, sys\nfrom unittest.mock import MagicMock\nclass Missing:\n    """Finds whatever nothing else finds: files of earlier steps, and packages this page doesn\'t have."""\n    def find_spec(self, name, path=None, target=None):\n        top = name.split(".")[0]\n        if top.startswith("_") or top in sys.stdlib_module_names:\n            return None\n        importlib.invalidate_caches()\n        real = importlib.machinery.PathFinder.find_spec(name, path)\n        return real or importlib.machinery.ModuleSpec(name, self, is_package=True)\n    def create_module(self, spec):\n        module = MagicMock()\n        module.__fake__ = True\n        return module\n    def exec_module(self, module):\n        pass\nbefore, missing, folder = set(sys.modules), Missing(), os.path.join(os.getcwd(), "src")\nsys.modules["solution"] = missing.create_module(None)  # dataclasses look their module up by name\nsys.meta_path.append(missing)\npaths = [p for p in sys.path if os.path.basename(p) != "src"]\nsys.path[:] = [folder, *paths]\nundo.append(lambda: sys.meta_path.remove(missing))\ndef forget():\n    """The learner\'s own modules: the next test starts without them."""\n    for name in set(sys.modules) - before:\n        if name.split(".")[0] not in sys.stdlib_module_names:\n            del sys.modules[name]\nundo.append(forget)\nundo.append(lambda: sys.path.__setitem__(slice(None), paths))\nimport threading, time\nclass Done(BaseException):\n    pass\nclass Story:\n    def __init__(self):\n        self.steps, self.idle = [], 0\n    def pause(self, *rest, **more):\n        if self.steps:\n            self.steps.pop(0)()\n        else:\n            self.idle += 1\n            if self.idle > 20:\n                raise Done()\n        return False\nstory = Story()\nreal_wait = threading.Event.wait\nundo.append(lambda: setattr(threading.Event, "wait", real_wait))\ntime.sleep = story.pause\nthreading.Event.wait = lambda self, timeout=None: story.pause() or self.is_set()\ntime.story, time.Done = story, Done\n')
def test_half_a_line_waits():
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

    import os, pathlib, time
    follow = pick("follow", "follow.py")
    log = pathlib.Path("app.log")
    def append(text):
        with open(log, "a") as file:
            file.write(text)
    def replace(text):
        """Rotation: the old file gets another name and a new file takes its place."""
        os.rename(log, "app.log.1")
        append(text)
    def shorten(text):
        with open(log, "w") as file:
            file.write(text)
    def watch(*steps):
        """The lines that follow yields while these things happen to the file, one at every pause."""
        time.story.steps, time.story.idle, lines = list(steps), 0, []
        source = follow(log, poll=0.01)
        try:
            for line in source:
                lines.append(line.rstrip("\r\n"))
                assert len(lines) < 50, f"follow yields the same lines again and again: {lines[:8]}"
        except time.Done:
            pass
        return lines

    append("old line\n")
    got = watch(lambda: append("first half, "), lambda: append("second half\n"))
    assert got == ["first half, second half"], f"a line written in two parts should come out once, when it is complete, but follow gave {got}"


@case('A rotated file', setup='import importlib.machinery, os, sys\nfrom unittest.mock import MagicMock\nclass Missing:\n    """Finds whatever nothing else finds: files of earlier steps, and packages this page doesn\'t have."""\n    def find_spec(self, name, path=None, target=None):\n        top = name.split(".")[0]\n        if top.startswith("_") or top in sys.stdlib_module_names:\n            return None\n        importlib.invalidate_caches()\n        real = importlib.machinery.PathFinder.find_spec(name, path)\n        return real or importlib.machinery.ModuleSpec(name, self, is_package=True)\n    def create_module(self, spec):\n        module = MagicMock()\n        module.__fake__ = True\n        return module\n    def exec_module(self, module):\n        pass\nbefore, missing, folder = set(sys.modules), Missing(), os.path.join(os.getcwd(), "src")\nsys.modules["solution"] = missing.create_module(None)  # dataclasses look their module up by name\nsys.meta_path.append(missing)\npaths = [p for p in sys.path if os.path.basename(p) != "src"]\nsys.path[:] = [folder, *paths]\nundo.append(lambda: sys.meta_path.remove(missing))\ndef forget():\n    """The learner\'s own modules: the next test starts without them."""\n    for name in set(sys.modules) - before:\n        if name.split(".")[0] not in sys.stdlib_module_names:\n            del sys.modules[name]\nundo.append(forget)\nundo.append(lambda: sys.path.__setitem__(slice(None), paths))\nimport threading, time\nclass Done(BaseException):\n    pass\nclass Story:\n    def __init__(self):\n        self.steps, self.idle = [], 0\n    def pause(self, *rest, **more):\n        if self.steps:\n            self.steps.pop(0)()\n        else:\n            self.idle += 1\n            if self.idle > 20:\n                raise Done()\n        return False\nstory = Story()\nreal_wait = threading.Event.wait\nundo.append(lambda: setattr(threading.Event, "wait", real_wait))\ntime.sleep = story.pause\nthreading.Event.wait = lambda self, timeout=None: story.pause() or self.is_set()\ntime.story, time.Done = story, Done\n')
def test_a_rotated_file():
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

    import os, pathlib, time
    follow = pick("follow", "follow.py")
    log = pathlib.Path("app.log")
    def append(text):
        with open(log, "a") as file:
            file.write(text)
    def replace(text):
        """Rotation: the old file gets another name and a new file takes its place."""
        os.rename(log, "app.log.1")
        append(text)
    def shorten(text):
        with open(log, "w") as file:
            file.write(text)
    def watch(*steps):
        """The lines that follow yields while these things happen to the file, one at every pause."""
        time.story.steps, time.story.idle, lines = list(steps), 0, []
        source = follow(log, poll=0.01)
        try:
            for line in source:
                lines.append(line.rstrip("\r\n"))
                assert len(lines) < 50, f"follow yields the same lines again and again: {lines[:8]}"
        except time.Done:
            pass
        return lines

    append("old line\n")
    got = watch(lambda: append("before\n"), lambda: replace("the first line of the new file\n"), lambda: append("after\n"))
    assert got == ["before", "the first line of the new file", "after"], f"the file was renamed and a new one took its place. follow should read the new file from its start, but it gave {got}"


@case('A truncated file', setup='import importlib.machinery, os, sys\nfrom unittest.mock import MagicMock\nclass Missing:\n    """Finds whatever nothing else finds: files of earlier steps, and packages this page doesn\'t have."""\n    def find_spec(self, name, path=None, target=None):\n        top = name.split(".")[0]\n        if top.startswith("_") or top in sys.stdlib_module_names:\n            return None\n        importlib.invalidate_caches()\n        real = importlib.machinery.PathFinder.find_spec(name, path)\n        return real or importlib.machinery.ModuleSpec(name, self, is_package=True)\n    def create_module(self, spec):\n        module = MagicMock()\n        module.__fake__ = True\n        return module\n    def exec_module(self, module):\n        pass\nbefore, missing, folder = set(sys.modules), Missing(), os.path.join(os.getcwd(), "src")\nsys.modules["solution"] = missing.create_module(None)  # dataclasses look their module up by name\nsys.meta_path.append(missing)\npaths = [p for p in sys.path if os.path.basename(p) != "src"]\nsys.path[:] = [folder, *paths]\nundo.append(lambda: sys.meta_path.remove(missing))\ndef forget():\n    """The learner\'s own modules: the next test starts without them."""\n    for name in set(sys.modules) - before:\n        if name.split(".")[0] not in sys.stdlib_module_names:\n            del sys.modules[name]\nundo.append(forget)\nundo.append(lambda: sys.path.__setitem__(slice(None), paths))\nimport threading, time\nclass Done(BaseException):\n    pass\nclass Story:\n    def __init__(self):\n        self.steps, self.idle = [], 0\n    def pause(self, *rest, **more):\n        if self.steps:\n            self.steps.pop(0)()\n        else:\n            self.idle += 1\n            if self.idle > 20:\n                raise Done()\n        return False\nstory = Story()\nreal_wait = threading.Event.wait\nundo.append(lambda: setattr(threading.Event, "wait", real_wait))\ntime.sleep = story.pause\nthreading.Event.wait = lambda self, timeout=None: story.pause() or self.is_set()\ntime.story, time.Done = story, Done\n')
def test_a_truncated_file():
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

    import os, pathlib, time
    follow = pick("follow", "follow.py")
    log = pathlib.Path("app.log")
    def append(text):
        with open(log, "a") as file:
            file.write(text)
    def replace(text):
        """Rotation: the old file gets another name and a new file takes its place."""
        os.rename(log, "app.log.1")
        append(text)
    def shorten(text):
        with open(log, "w") as file:
            file.write(text)
    def watch(*steps):
        """The lines that follow yields while these things happen to the file, one at every pause."""
        time.story.steps, time.story.idle, lines = list(steps), 0, []
        source = follow(log, poll=0.01)
        try:
            for line in source:
                lines.append(line.rstrip("\r\n"))
                assert len(lines) < 50, f"follow yields the same lines again and again: {lines[:8]}"
        except time.Done:
            pass
        return lines

    append("a long line that was there before\n")
    got = watch(lambda: append("before\n"), lambda: shorten("new\n"), lambda: append("after\n"))
    assert got == ["before", "new", "after"], f"the file was emptied and written again. follow should go on from its start, but it gave {got}"
