"""Hidden tests for exercise 10.1a, "Greetings module".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('greetings.py defines greet')
def test_greetings_py_defines_greet():
    import importlib, sys, re
    assert re.search(r"^#\s*-{2,}\s*greetings\.py\s*-{2,}\s*$", code, re.M), "Start the module with the marker line  # --- greetings.py ---"
    sys.modules.pop("greetings", None)
    g = capture(importlib.import_module, "greetings")[0]
    assert callable(getattr(g, "greet", None)), "greetings.py should define a function greet(name)"
    r = g.greet("Ada")
    assert isinstance(r, str) and "Ada" in r, "greet('Ada') should return a greeting that includes Ada"


@case('The app imports it, and the test code stays quiet')
def test_the_app_imports_it_and_the_test_code_stays_quiet():
    import importlib, sys
    g = sys.modules.get("greetings") or importlib.import_module("greetings")
    assert "greetings" in sys.modules, "The last file should import greetings"
    src = open("greetings.py", encoding="utf-8").read()
    assert "__name__" in src and "__main__" in src, "Put the test code in greetings.py under  if __name__ == \"__main__\":"
    assert g.greet("Grace") in out or "Grace" in out or "Ada" in out, "The app should print at least one greeting made with greetings.greet"
    import io, contextlib
    buf = io.StringIO()
    sys.modules.pop("greetings", None)
    with contextlib.redirect_stdout(buf):
        importlib.import_module("greetings")
    assert buf.getvalue() == "", "Importing greetings printed: " + buf.getvalue().strip()[:80] + ". Move test code under if __name__ == \"__main__\":"
