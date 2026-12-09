"""Hidden tests for exercise 6.5b, "Global trap".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Fixed version passes the value in')
def test_fixed_version_passes_the_value_in():
    import types
    funcs = [v for k, v in ns.items() if isinstance(v, types.FunctionType) and v.__code__.co_filename == 'solution.py']
    ok = False
    for f in funcs:
        try:
            if f.__code__.co_argcount >= 2 and capture(f, 5, 10)[0] == 15:
                ok = True
        except Exception:
            pass
    assert ok, 'Write a fixed function that takes the current score and the points, and returns the new score'
