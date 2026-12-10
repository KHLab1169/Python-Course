"""Hidden tests for exercise 10.1b, "A small package".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('A shapes package with circle and square')
def test_a_shapes_package_with_circle_and_square():
    import os, importlib, sys, math
    assert os.path.isdir("shapes"), "Create a folder package called shapes, using marker lines like  # --- shapes/circle.py ---"
    for name in ("circle", "square"):
        assert os.path.exists(os.path.join("shapes", name + ".py")), f"Add shapes/{name}.py"
    c = importlib.import_module("shapes.circle"); s = importlib.import_module("shapes.square")
    fc = next((getattr(c, n) for n in dir(c) if callable(getattr(c, n)) and not n.startswith("_") and getattr(getattr(c, n), "__module__", "") == "shapes.circle"), None)
    fs = next((getattr(s, n) for n in dir(s) if callable(getattr(s, n)) and not n.startswith("_") and getattr(getattr(s, n), "__module__", "") == "shapes.square"), None)
    assert fc and abs(fc(2) - math.pi * 4) < 1e-6, "shapes/circle.py should have an area function: area(2) is about 12.57"
    assert fs and fs(3) == 9, "shapes/square.py should have an area function: area(3) is 9"


@case('The script imports from the package')
def test_the_script_imports_from_the_package():
    import sys
    assert any(k == "shapes" or k.startswith("shapes.") for k in sys.modules), "The last file should import from shapes"
    assert out.strip(), "Print a few areas so you can see the imports worked"
