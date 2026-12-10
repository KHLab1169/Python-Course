"""Hidden tests for exercise 10.2b, "Choose what to export".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('__all__ exports greet only')
def test_all_exports_greet_only():
    import importlib, sys
    sys.modules.pop("greetings", None)
    g = capture(importlib.import_module, "greetings")[0]
    assert hasattr(g, "__all__"), "Set __all__ in greetings.py, for example __all__ = [\"greet\"]"
    assert "greet" in g.__all__, "__all__ should include greet"
    others = [n for n in dir(g) if callable(getattr(g, n)) and not n.startswith("_") and getattr(getattr(g, n), "__module__", "") == "greetings" and n not in g.__all__]
    assert others, "Add a second function, such as farewell, that is left out of __all__"


@case('import * brings in only what __all__ lists')
def test_import_brings_in_only_what_all_lists():
    import re
    assert re.search(r"from\s+greetings\s+import\s+\*", code), "Use  from greetings import *  in the last file"
    low = out.lower()
    assert "true" in low and "false" in low, "Print which names arrived, for example  greet arrived: True  and  farewell arrived: False"
