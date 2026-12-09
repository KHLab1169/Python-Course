"""Hidden tests for exercise 8.3b, "Travel up".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Prints a traceback')
def test_prints_a_traceback():
    assert 'Traceback (most recent call last)' in out, 'Print the traceback with traceback.print_exc() inside the except block'


@case('Three functions')
def test_three_functions():
    import types
    funcs = [v for k, v in ns.items() if isinstance(v, types.FunctionType) and v.__code__.co_filename == 'solution.py']
    assert len(funcs) >= 3, 'Write three functions that call each other'
