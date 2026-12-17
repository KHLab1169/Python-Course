"""Hidden tests for exercise A7.4a, "Docstring pass".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Every public function has a docstring with a doctest')
def test_every_public_function_has_a_docstring_with_a_doc():
    import ast
    functions = [n for n in ast.parse(code).body if isinstance(n, ast.FunctionDef) and not n.name.startswith("_") and n.name != "main"]

    assert functions, "Paste your module here"
    for function in functions:
        text = ast.get_docstring(function) or ""
        assert text, f"{function.name}() has no docstring"
        assert ">>>" in text, f"The docstring of {function.name}() has no example that starts with >>>"
        assert "Returns" in text, f"The docstring of {function.name}() has no Returns section"


@case('The doctests pass')
def test_the_doctests_pass():
    import ast
    functions = [n for n in ast.parse(code).body if isinstance(n, ast.FunctionDef) and not n.name.startswith("_") and n.name != "main"]

    import doctest
    finder, runner = doctest.DocTestFinder(recurse=False), doctest.DocTestRunner(verbose=False)
    assert functions, "Paste your module here"
    for function in functions:
        for test in finder.find(ns[function.name], function.name, module=False, globs=dict(ns)):
            report = []
            runner.run(test, out=report.append)
            assert not report, f"A doctest of {function.name}() fails:\n" + "".join(report)[-300:]


@case('One shows an error')
def test_one_shows_an_error():
    import ast
    functions = [n for n in ast.parse(code).body if isinstance(n, ast.FunctionDef) and not n.name.startswith("_") and n.name != "main"]

    assert any("Traceback (most recent call last)" in (ast.get_docstring(f) or "") for f in functions), "Show an error in one doctest: start its output with Traceback (most recent call last):"
