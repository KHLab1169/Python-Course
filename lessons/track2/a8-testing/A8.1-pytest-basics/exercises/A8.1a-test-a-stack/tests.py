"""Hidden tests for exercise A8.1a, "Test a stack".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Eight tests', setup='import importlib.machinery, os, sys\nfrom unittest.mock import MagicMock\nclass Missing:\n    """Finds whatever nothing else finds: files of earlier steps, and packages this page doesn\'t have."""\n    def find_spec(self, name, path=None, target=None):\n        top = name.split(".")[0]\n        if top.startswith("_") or top in sys.stdlib_module_names:\n            return None\n        importlib.invalidate_caches()\n        real = importlib.machinery.PathFinder.find_spec(name, path)\n        return real or importlib.machinery.ModuleSpec(name, self, is_package=True)\n    def create_module(self, spec):\n        module = MagicMock()\n        module.__fake__ = True\n        return module\n    def exec_module(self, module):\n        pass\nbefore, missing, folder = set(sys.modules), Missing(), os.path.join(os.getcwd(), "src")\nsys.modules["solution"] = missing.create_module(None)  # dataclasses look their module up by name\nsys.meta_path.append(missing)\npaths = [p for p in sys.path if os.path.basename(p) != "src"]\nsys.path[:] = [folder, *paths]\nundo.append(lambda: sys.meta_path.remove(missing))\ndef forget():\n    """The learner\'s own modules: the next test starts without them."""\n    for name in set(sys.modules) - before:\n        if name.split(".")[0] not in sys.stdlib_module_names:\n            del sys.modules[name]\nundo.append(forget)\nundo.append(lambda: sys.path.__setitem__(slice(None), paths))\n')
def test_eight_tests():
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

    import re
    tests = re.findall(r"(?m)^\s*(?:async )?def (test_\w+)", code)
    assert len(set(tests)) >= 8, f"Write 8 tests. The code has {len(set(tests))} functions whose name starts with test_"


@case('The stack itself', setup='import importlib.machinery, os, sys\nfrom unittest.mock import MagicMock\nclass Missing:\n    """Finds whatever nothing else finds: files of earlier steps, and packages this page doesn\'t have."""\n    def find_spec(self, name, path=None, target=None):\n        top = name.split(".")[0]\n        if top.startswith("_") or top in sys.stdlib_module_names:\n            return None\n        importlib.invalidate_caches()\n        real = importlib.machinery.PathFinder.find_spec(name, path)\n        return real or importlib.machinery.ModuleSpec(name, self, is_package=True)\n    def create_module(self, spec):\n        module = MagicMock()\n        module.__fake__ = True\n        return module\n    def exec_module(self, module):\n        pass\nbefore, missing, folder = set(sys.modules), Missing(), os.path.join(os.getcwd(), "src")\nsys.modules["solution"] = missing.create_module(None)  # dataclasses look their module up by name\nsys.meta_path.append(missing)\npaths = [p for p in sys.path if os.path.basename(p) != "src"]\nsys.path[:] = [folder, *paths]\nundo.append(lambda: sys.meta_path.remove(missing))\ndef forget():\n    """The learner\'s own modules: the next test starts without them."""\n    for name in set(sys.modules) - before:\n        if name.split(".")[0] not in sys.stdlib_module_names:\n            del sys.modules[name]\nundo.append(forget)\nundo.append(lambda: sys.path.__setitem__(slice(None), paths))\n')
def test_the_stack_itself():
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

    Stack = pick("Stack", "stack.py")
    stack = Stack()
    assert len(stack) == 0, "A new Stack should be empty"
    for item in (1, 2, 3):
        stack.push(item)
    assert [stack.pop(), stack.pop(), stack.pop()] == [3, 2, 1], "pop() should return the newest item first"


@case('Its own errors', setup='import importlib.machinery, os, sys\nfrom unittest.mock import MagicMock\nclass Missing:\n    """Finds whatever nothing else finds: files of earlier steps, and packages this page doesn\'t have."""\n    def find_spec(self, name, path=None, target=None):\n        top = name.split(".")[0]\n        if top.startswith("_") or top in sys.stdlib_module_names:\n            return None\n        importlib.invalidate_caches()\n        real = importlib.machinery.PathFinder.find_spec(name, path)\n        return real or importlib.machinery.ModuleSpec(name, self, is_package=True)\n    def create_module(self, spec):\n        module = MagicMock()\n        module.__fake__ = True\n        return module\n    def exec_module(self, module):\n        pass\nbefore, missing, folder = set(sys.modules), Missing(), os.path.join(os.getcwd(), "src")\nsys.modules["solution"] = missing.create_module(None)  # dataclasses look their module up by name\nsys.meta_path.append(missing)\npaths = [p for p in sys.path if os.path.basename(p) != "src"]\nsys.path[:] = [folder, *paths]\nundo.append(lambda: sys.meta_path.remove(missing))\ndef forget():\n    """The learner\'s own modules: the next test starts without them."""\n    for name in set(sys.modules) - before:\n        if name.split(".")[0] not in sys.stdlib_module_names:\n            del sys.modules[name]\nundo.append(forget)\nundo.append(lambda: sys.path.__setitem__(slice(None), paths))\n')
def test_its_own_errors():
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

    Stack, StackEmpty, StackFull = (pick(n, "stack.py") for n in ("Stack", "StackEmpty", "StackFull"))
    def raises(error, call, *args):
        try:
            call(*args)
        except error:
            return True
        return False
    assert raises(StackEmpty, Stack().pop), "pop() on an empty Stack should raise StackEmpty"
    full = Stack(capacity=1)
    full.push("a")
    assert raises(StackFull, full.push, "b"), "push() on a full Stack should raise StackFull"
    assert len(full) == 1, "A push that was refused should leave the stack as it was"
