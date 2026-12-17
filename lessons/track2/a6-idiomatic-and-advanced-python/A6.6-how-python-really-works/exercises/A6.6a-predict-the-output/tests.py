"""Hidden tests for exercise A6.6a, "Predict the output".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Ten snippets')
def test_ten_snippets():
    lines = [line for line in out.splitlines() if line.strip()]
    assert len(lines) >= 10, f"Print a result for each of the ten snippets. The program printed {len(lines)} lines"


@case('The four topics')
def test_the_four_topics():
    import ast
    tree = ast.parse(code)
    nodes = list(ast.walk(tree))
    assert any(isinstance(n, (ast.FunctionDef, ast.Lambda)) and any(isinstance(d, (ast.List, ast.Dict, ast.Set, ast.Call)) for d in n.args.defaults) for n in nodes), "No snippet has a mutable default argument, such as bucket=[]"
    assert any(isinstance(n, ast.Compare) and any(isinstance(o, (ast.Is, ast.IsNot)) for o in n.ops) for n in nodes), "No snippet uses is"
    assert any(isinstance(n, ast.Compare) and any(isinstance(o, (ast.Eq, ast.NotEq)) for o in n.ops) for n in nodes), "No snippet uses =="
    assert any(isinstance(n, (ast.For, ast.ListComp, ast.GeneratorExp, ast.DictComp)) and any(isinstance(m, (ast.Lambda, ast.FunctionDef)) for m in ast.walk(n)) for n in nodes), "No snippet makes functions in a loop, which shows late binding"
