import ast

SOURCE = '''
import time
def test_total_adds_prices():
    assert total([1, 2]) == 3

def test_runs():
    total([1, 2])

def test_always():
    assert True

def test_sleepy_but_real():
    time.sleep(1)
    assert total([]) == 0

def test_error_is_raised():
    with pytest.raises(ValueError):
        total([1], discount=2)
'''

FORBIDDEN = {("time", "sleep"), ("os", "system"), ("requests", "get")}

def problems(func):
    found = []
    asserts = [n for n in ast.walk(func) if isinstance(n, ast.Assert)]
    real = [a for a in asserts if not isinstance(a.test, ast.Constant)]
    raises = any(isinstance(n, ast.Attribute) and n.attr == "raises" for n in ast.walk(func))
    if not real and not raises:
        found.append("no meaningful assertion")
    for n in ast.walk(func):
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and isinstance(n.func.value, ast.Name):
            if (n.func.value.id, n.func.attr) in FORBIDDEN:
                found.append(f"forbidden call {n.func.value.id}.{n.func.attr}")
    return found

for node in ast.parse(SOURCE).body:
    if isinstance(node, ast.FunctionDef) and node.name.startswith("test_"):
        issues = problems(node)
        print(f"{'REJECT' if issues else 'keep  '} {node.name:26} {', '.join(issues)}")