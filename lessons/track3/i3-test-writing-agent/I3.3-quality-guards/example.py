import ast

source = """
def test_total():
    assert total([1, 2]) == 3

def test_runs():
    total([1, 2])

def test_always():
    assert True
"""

tree = ast.parse(source)
for fn in ast.walk(tree):
    if isinstance(fn, ast.FunctionDef):
        asserts = [node for node in ast.walk(fn) if isinstance(node, ast.Assert)]
        shown = [ast.unparse(a.test) for a in asserts]
        print(f"{fn.name:<12} asserts: {shown if shown else 'none'}")
