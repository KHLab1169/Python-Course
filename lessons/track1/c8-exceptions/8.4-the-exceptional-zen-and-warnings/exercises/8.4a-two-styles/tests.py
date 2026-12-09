"""Hidden tests for exercise 8.4a, "Two styles".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Both find a known name')
def test_both_find_a_known_name():
    import types
    funcs = [v for k, v in ns.items() if isinstance(v, types.FunctionType) and v.__code__.co_filename == 'solution.py']
    d = next(v for v in ns.values() if isinstance(v, dict) and v)
    k = next(iter(d))
    fs = [f for f in funcs if f.__code__.co_argcount == 1]
    good = [f for f in fs if capture(f, k)[0] == d[k]]
    assert len(good) >= 2, 'Both functions should return the value for a key that is in the dictionary'


@case('Both handle a missing name')
def test_both_handle_a_missing_name():
    import types
    funcs = [v for k, v in ns.items() if isinstance(v, types.FunctionType) and v.__code__.co_filename == 'solution.py']
    fs = [f for f in funcs if f.__code__.co_argcount == 1]
    ok = 0
    for f in fs:
        try:
            capture(f, 'Nobody_xyz')
            ok += 1
        except KeyError:
            pass
    assert ok >= 2, 'Neither function should crash for a missing key: check with in, or catch KeyError'
