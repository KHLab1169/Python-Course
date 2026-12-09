# --- testpilot/guards.py ---
"""Reject generated tests that add coverage without checking anything."""
import ast


def _is_raises(expr: ast.expr) -> bool:
    if not isinstance(expr, ast.Call):
        return False
    func = expr.func
    return (isinstance(func, ast.Attribute) and func.attr == "raises") or (isinstance(func, ast.Name) and func.id == "raises")


def _constant_only(test: ast.expr) -> bool:
    if isinstance(test, ast.Constant):
        return bool(test.value)
    if isinstance(test, ast.Compare):
        return all(isinstance(part, ast.Constant) for part in [test.left, *test.comparators])
    return False


def check_test_source(source: str) -> list[str]:
    """Problems that make a test file worthless; an empty list means it may be written."""
    try:
        tree = ast.parse(source)
    except SyntaxError as err:
        return [f"syntax error on line {err.lineno}: {err.msg}"]
    tests = [n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name.startswith("test")]
    if not tests:
        return ["no test functions found"]
    problems, seen = [], set()
    for fn in tests:
        if fn.name in seen:
            problems.append(f"duplicate test name {fn.name}")
        seen.add(fn.name)
        asserts = [n for n in ast.walk(fn) if isinstance(n, ast.Assert)]
        raises = any(isinstance(n, ast.With) and any(_is_raises(item.context_expr) for item in n.items) for n in ast.walk(fn))
        if not asserts and not raises:
            problems.append(f"{fn.name} has no assertions")
        problems += [f"{fn.name} asserts a constant: {ast.unparse(a.test)}" for a in asserts if _constant_only(a.test)]
    return problems


if __name__ == "__main__":
    import tempfile
    from pathlib import Path

    from testpilot.samples import PRICING_TESTS_FULL
    from testpilot.tools import ToolBox

    weak = """from pricing import shipping

def test_shipping():
    shipping(50)

def test_shipping():
    assert 1 == 1

def test_ok():
    assert True
"""
    print("full tests:", check_test_source(PRICING_TESTS_FULL))
    for problem in check_test_source(weak):
        print("weak tests:", problem)
    print("broken file:", check_test_source("def test_x(:\n    pass"))
    with tempfile.TemporaryDirectory() as tmp:
        box = ToolBox(Path(tmp), guard=check_test_source)
        print("via toolbox:", box.dispatch("write_test", {"name": "test_weak.py", "content": weak})["error"][:60] + "...")
