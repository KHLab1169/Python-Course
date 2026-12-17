"""Hidden tests for exercise A7.Pa, "Strict green".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Every function is annotated')
def test_every_function_is_annotated():
    import ast
    tree = ast.parse(code)
    functions = [n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
    def open_ends(function):
        """The parameters without a type, and 'return' if the return type is missing."""
        a = function.args
        every = [*a.posonlyargs, *a.args, *a.kwonlyargs, *filter(None, (a.vararg, a.kwarg))]
        missing = [p.arg for p in every if p.annotation is None and p.arg not in ("self", "cls")]
        return missing + ([] if function.returns or function.name == "__init__" and every[1:] and not missing else ["return"])

    assert functions, "Paste your annotated module here"
    for function in functions:
        missing = open_ends(function)
        assert not missing, f"{function.name}() has no type for: {', '.join(missing)}"


@case('No Any and no ignored errors')
def test_no_any_and_no_ignored_errors():
    import ast
    tree = ast.parse(code)
    functions = [n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
    def open_ends(function):
        """The parameters without a type, and 'return' if the return type is missing."""
        a = function.args
        every = [*a.posonlyargs, *a.args, *a.kwonlyargs, *filter(None, (a.vararg, a.kwarg))]
        missing = [p.arg for p in every if p.annotation is None and p.arg not in ("self", "cls")]
        return missing + ([] if function.returns or function.name == "__init__" and every[1:] and not missing else ["return"])

    import io, tokenize
    comments = [t.string for t in tokenize.generate_tokens(io.StringIO(code).readline) if t.type == tokenize.COMMENT]
    assert functions, "Paste your annotated module here"
    assert not any(c.replace(" ", "").startswith("#type:ignore") for c in comments), "There is still a # type: ignore comment"
    used = [n for n in ast.walk(tree) if isinstance(n, ast.Name) and n.id == "Any" or isinstance(n, ast.Attribute) and n.attr == "Any"]
    assert not used, f"Any is used on line {used[0].lineno}: give the real type"


@case('The saved JSON has a TypedDict')
def test_the_saved_json_has_a_typeddict():
    import ast
    tree = ast.parse(code)
    functions = [n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
    def open_ends(function):
        """The parameters without a type, and 'return' if the return type is missing."""
        a = function.args
        every = [*a.posonlyargs, *a.args, *a.kwonlyargs, *filter(None, (a.vararg, a.kwarg))]
        missing = [p.arg for p in every if p.annotation is None and p.arg not in ("self", "cls")]
        return missing + ([] if function.returns or function.name == "__init__" and every[1:] and not missing else ["return"])

    from typing import is_typeddict
    assert any(is_typeddict(value) for value in ns.values()), "Describe the saved JSON with a TypedDict"
