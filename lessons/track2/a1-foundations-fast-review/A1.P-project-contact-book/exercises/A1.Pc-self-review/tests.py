"""Hidden tests for exercise A1.Pc, "Self review".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Short functions', static=True)
def test_short_functions():
    import ast
    functions = [node for node in ast.walk(ast.parse(code)) if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))]
    assert len(functions) >= 3, f"Paste your whole contact book here, split into functions (found {len(functions)})"

    def lines(function):
        body = function.body[1:] if ast.get_docstring(function) is not None else function.body
        if not body:
            return 0
        text = code.splitlines()[body[0].lineno - 1 : function.end_lineno]
        return sum(1 for line in text if line.strip() and not line.strip().startswith("#"))

    long = [f"{f.name} ({lines(f)} lines)" for f in functions if lines(f) >= 20]
    assert not long, "These functions have 20 lines or more, not counting the docstring, comments and blank lines: " + ", ".join(long)


@case('A docstring in every function', static=True)
def test_a_docstring_in_every_function():
    import ast
    functions = [node for node in ast.walk(ast.parse(code)) if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))]
    assert len(functions) >= 3, f"Paste your whole contact book here, split into functions (found {len(functions)})"

    missing = [f.name for f in functions if not (ast.get_docstring(f) or "").strip()]
    assert not missing, "These functions have no docstring: " + ", ".join(missing)
