"""Hidden tests for exercise I3.2a, "Agent loop".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('The target is reached', setup='import importlib.machinery, os, sys\nfrom unittest.mock import MagicMock\nclass Missing:\n    """Finds whatever nothing else finds: files of earlier steps, and packages this page doesn\'t have."""\n    def find_spec(self, name, path=None, target=None):\n        top = name.split(".")[0]\n        if top.startswith("_") or top in sys.stdlib_module_names:\n            return None\n        importlib.invalidate_caches()\n        real = importlib.machinery.PathFinder.find_spec(name, path)\n        return real or importlib.machinery.ModuleSpec(name, self, is_package=True)\n    def create_module(self, spec):\n        module = MagicMock()\n        module.__fake__ = True\n        return module\n    def exec_module(self, module):\n        pass\nbefore, missing, folder = set(sys.modules), Missing(), os.path.join(os.getcwd(), "src")\nsys.modules["solution"] = missing.create_module(None)  # dataclasses look their module up by name\nsys.meta_path.append(missing)\npaths = [p for p in sys.path if os.path.basename(p) != "src"]\nsys.path[:] = [folder, *paths]\nundo.append(lambda: sys.meta_path.remove(missing))\ndef forget():\n    """The learner\'s own modules: the next test starts without them."""\n    for name in set(sys.modules) - before:\n        if name.split(".")[0] not in sys.stdlib_module_names:\n            del sys.modules[name]\nundo.append(forget)\nundo.append(lambda: sys.path.__setitem__(slice(None), paths))\n')
def test_the_target_is_reached():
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

    import copy
    from types import SimpleNamespace
    TestAgent = pick("TestAgent", "agent.py")
    def turn(*tools, tokens=(100, 10), text=""):
        return SimpleNamespace(text=text, input_tokens=tokens[0], output_tokens=tokens[1], tool_calls=tuple(SimpleNamespace(id=f"call-{name}-{i}", name=name, args={"path": "calc.py"} if name == "read_file" else {}) for i, name in enumerate(tools)))
    class Model:
        """Plays back prepared replies and keeps the messages it was sent."""
        def __init__(self, *replies, forever=None):
            self.replies, self.forever, self.seen = list(replies), forever, []
        def chat(self, system, messages, tools):
            self.seen.append(copy.deepcopy(messages))
            if len(self.seen) > 60:
                raise AssertionError("the agent asked the model 60 times and is still going: it needs a step limit")
            return self.replies.pop(0) if self.replies else self.forever or turn(text="I am done.")
    class Tools:
        schemas = [{"name": "read_file", "description": "", "input_schema": {"type": "object"}}, {"name": "run_tests", "description": "", "input_schema": {"type": "object"}}]
        def __init__(self, *runs):
            self.runs, self.calls = list(runs), []
        def dispatch(self, name, args):
            self.calls.append((name, args))
            if name == "run_tests":
                return dict(self.runs.pop(0) if len(self.runs) > 1 else self.runs[0])
            return {"content": "def add(a, b): ..."}
    GREEN = {"passed": 3, "failed": 0, "errors": 0, "timed_out": False, "coverage": 95.0}
    LOW = {**GREEN, "coverage": 60.0}
    RED = {**GREEN, "failed": 1}
    def agent(model, tools, **options):
        return TestAgent(model, tools, "calc", **{"target": 90.0, "max_steps": 12, "token_budget": 200_000, **options}).run()

    got = agent(Model(turn("read_file"), turn("run_tests"), forever=turn("read_file")), Tools(GREEN))
    assert got.stop_reason == "target_reached", f"the tests were green with 95% coverage and the target is 90, so the reason should be 'target_reached', but it was {got.stop_reason!r}"
    assert got.steps == 2, f"the model was asked twice, but steps is {got.steps!r}"
    for run, what in [(RED, "a test failed"), (LOW, "the coverage was only 60%")]:
        got = agent(Model(turn("run_tests")), Tools(run))
        assert got.stop_reason == "model_done", f"{what}, so the target isn't reached; then the model stopped, so the reason should be 'model_done', but it was {got.stop_reason!r}"


@case('Steps and tokens run out', setup='import importlib.machinery, os, sys\nfrom unittest.mock import MagicMock\nclass Missing:\n    """Finds whatever nothing else finds: files of earlier steps, and packages this page doesn\'t have."""\n    def find_spec(self, name, path=None, target=None):\n        top = name.split(".")[0]\n        if top.startswith("_") or top in sys.stdlib_module_names:\n            return None\n        importlib.invalidate_caches()\n        real = importlib.machinery.PathFinder.find_spec(name, path)\n        return real or importlib.machinery.ModuleSpec(name, self, is_package=True)\n    def create_module(self, spec):\n        module = MagicMock()\n        module.__fake__ = True\n        return module\n    def exec_module(self, module):\n        pass\nbefore, missing, folder = set(sys.modules), Missing(), os.path.join(os.getcwd(), "src")\nsys.modules["solution"] = missing.create_module(None)  # dataclasses look their module up by name\nsys.meta_path.append(missing)\npaths = [p for p in sys.path if os.path.basename(p) != "src"]\nsys.path[:] = [folder, *paths]\nundo.append(lambda: sys.meta_path.remove(missing))\ndef forget():\n    """The learner\'s own modules: the next test starts without them."""\n    for name in set(sys.modules) - before:\n        if name.split(".")[0] not in sys.stdlib_module_names:\n            del sys.modules[name]\nundo.append(forget)\nundo.append(lambda: sys.path.__setitem__(slice(None), paths))\n')
def test_steps_and_tokens_run_out():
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

    import copy
    from types import SimpleNamespace
    TestAgent = pick("TestAgent", "agent.py")
    def turn(*tools, tokens=(100, 10), text=""):
        return SimpleNamespace(text=text, input_tokens=tokens[0], output_tokens=tokens[1], tool_calls=tuple(SimpleNamespace(id=f"call-{name}-{i}", name=name, args={"path": "calc.py"} if name == "read_file" else {}) for i, name in enumerate(tools)))
    class Model:
        """Plays back prepared replies and keeps the messages it was sent."""
        def __init__(self, *replies, forever=None):
            self.replies, self.forever, self.seen = list(replies), forever, []
        def chat(self, system, messages, tools):
            self.seen.append(copy.deepcopy(messages))
            if len(self.seen) > 60:
                raise AssertionError("the agent asked the model 60 times and is still going: it needs a step limit")
            return self.replies.pop(0) if self.replies else self.forever or turn(text="I am done.")
    class Tools:
        schemas = [{"name": "read_file", "description": "", "input_schema": {"type": "object"}}, {"name": "run_tests", "description": "", "input_schema": {"type": "object"}}]
        def __init__(self, *runs):
            self.runs, self.calls = list(runs), []
        def dispatch(self, name, args):
            self.calls.append((name, args))
            if name == "run_tests":
                return dict(self.runs.pop(0) if len(self.runs) > 1 else self.runs[0])
            return {"content": "def add(a, b): ..."}
    GREEN = {"passed": 3, "failed": 0, "errors": 0, "timed_out": False, "coverage": 95.0}
    LOW = {**GREEN, "coverage": 60.0}
    RED = {**GREEN, "failed": 1}
    def agent(model, tools, **options):
        return TestAgent(model, tools, "calc", **{"target": 90.0, "max_steps": 12, "token_budget": 200_000, **options}).run()

    model = Model(forever=turn("read_file"))
    got = agent(model, Tools(GREEN), max_steps=3)
    assert got.stop_reason == "max_steps", f"the model kept calling tools, so after max_steps the reason should be 'max_steps', but it was {got.stop_reason!r}"
    assert len(model.seen) == 3, f"with max_steps=3 the model should be asked 3 times, but it was asked {len(model.seen)} times"
    model = Model(forever=turn("read_file", tokens=(500, 200)))
    got = agent(model, Tools(GREEN), token_budget=2000)
    assert got.stop_reason == "budget_exhausted", f"each step used 700 tokens and the budget was 2000, so the reason should be 'budget_exhausted', but it was {got.stop_reason!r}"
    assert len(model.seen) in (2, 3), f"700 tokens a step and a budget of 2000 give about 3 steps, but there were {len(model.seen)}"


@case('The model sees the results', setup='import importlib.machinery, os, sys\nfrom unittest.mock import MagicMock\nclass Missing:\n    """Finds whatever nothing else finds: files of earlier steps, and packages this page doesn\'t have."""\n    def find_spec(self, name, path=None, target=None):\n        top = name.split(".")[0]\n        if top.startswith("_") or top in sys.stdlib_module_names:\n            return None\n        importlib.invalidate_caches()\n        real = importlib.machinery.PathFinder.find_spec(name, path)\n        return real or importlib.machinery.ModuleSpec(name, self, is_package=True)\n    def create_module(self, spec):\n        module = MagicMock()\n        module.__fake__ = True\n        return module\n    def exec_module(self, module):\n        pass\nbefore, missing, folder = set(sys.modules), Missing(), os.path.join(os.getcwd(), "src")\nsys.modules["solution"] = missing.create_module(None)  # dataclasses look their module up by name\nsys.meta_path.append(missing)\npaths = [p for p in sys.path if os.path.basename(p) != "src"]\nsys.path[:] = [folder, *paths]\nundo.append(lambda: sys.meta_path.remove(missing))\ndef forget():\n    """The learner\'s own modules: the next test starts without them."""\n    for name in set(sys.modules) - before:\n        if name.split(".")[0] not in sys.stdlib_module_names:\n            del sys.modules[name]\nundo.append(forget)\nundo.append(lambda: sys.path.__setitem__(slice(None), paths))\n')
def test_the_model_sees_the_results():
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

    import copy
    from types import SimpleNamespace
    TestAgent = pick("TestAgent", "agent.py")
    def turn(*tools, tokens=(100, 10), text=""):
        return SimpleNamespace(text=text, input_tokens=tokens[0], output_tokens=tokens[1], tool_calls=tuple(SimpleNamespace(id=f"call-{name}-{i}", name=name, args={"path": "calc.py"} if name == "read_file" else {}) for i, name in enumerate(tools)))
    class Model:
        """Plays back prepared replies and keeps the messages it was sent."""
        def __init__(self, *replies, forever=None):
            self.replies, self.forever, self.seen = list(replies), forever, []
        def chat(self, system, messages, tools):
            self.seen.append(copy.deepcopy(messages))
            if len(self.seen) > 60:
                raise AssertionError("the agent asked the model 60 times and is still going: it needs a step limit")
            return self.replies.pop(0) if self.replies else self.forever or turn(text="I am done.")
    class Tools:
        schemas = [{"name": "read_file", "description": "", "input_schema": {"type": "object"}}, {"name": "run_tests", "description": "", "input_schema": {"type": "object"}}]
        def __init__(self, *runs):
            self.runs, self.calls = list(runs), []
        def dispatch(self, name, args):
            self.calls.append((name, args))
            if name == "run_tests":
                return dict(self.runs.pop(0) if len(self.runs) > 1 else self.runs[0])
            return {"content": "def add(a, b): ..."}
    GREEN = {"passed": 3, "failed": 0, "errors": 0, "timed_out": False, "coverage": 95.0}
    LOW = {**GREEN, "coverage": 60.0}
    RED = {**GREEN, "failed": 1}
    def agent(model, tools, **options):
        return TestAgent(model, tools, "calc", **{"target": 90.0, "max_steps": 12, "token_budget": 200_000, **options}).run()

    model, tools = Model(turn("read_file", "run_tests"), turn("run_tests")), Tools(LOW)
    agent(model, tools)
    assert [name for name, _ in tools.calls] == ["read_file", "run_tests", "run_tests"], f"the model asked for read_file, run_tests and run_tests, but the tools that ran were {[name for name, _ in tools.calls]}"
    assert tools.calls[0][1] == {"path": "calc.py"}, f"read_file should get the model's arguments, but it got {tools.calls[0][1]!r}"
    assert len(model.seen) == 3, f"the model should be asked again after each round of tools, but it was asked {len(model.seen)} times"
    first, second, third = model.seen
    assert first and first[0]["role"] == "user", f"the history should start with a user message, but it is {first!r}"
    assert second[:len(first)] == first and third[:len(second)] == second, "each request should send the whole history so far, with the new messages at the end"
    assert [m["role"] for m in third] == ["user", "assistant", "user", "assistant", "user"], f"the roles should take turns, but they are {[m['role'] for m in third]}"
    uses = [b["id"] for b in second[-2]["content"] if b["type"] == "tool_use"]
    results = [b["tool_use_id"] for b in second[-1]["content"] if b["type"] == "tool_result"]
    assert uses == results == ["call-read_file-0", "call-run_tests-1"], f"two calls need two tool_use blocks and two tool_result blocks with the same ids, but the ids were {uses} and {results}"
    assert "60.0" in str(second[-1]["content"]), f"the result of run_tests should reach the model, but the message was {second[-1]!r}"
