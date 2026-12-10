"""Hidden tests for exercise 6.6b, "Binary search".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Finds positions')
def test_finds_positions():
    import types
    funcs = [v for k, v in ns.items() if isinstance(v, types.FunctionType) and v.__code__.co_filename == 'solution.py']
    fs = [f for f in funcs if 'search' in f.__name__] or funcs
    f = fs[0]
    nums = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    for t, want in [(23, 5), (2, 0), (91, 9), (12, 3)]:
        assert f(nums, t) == want, f'Searching for {t} should give position {want}'


@case('Missing number gives None')
def test_missing_number_gives_none():
    import types
    funcs = [v for k, v in ns.items() if isinstance(v, types.FunctionType) and v.__code__.co_filename == 'solution.py']
    fs = [f for f in funcs if 'search' in f.__name__] or funcs
    assert fs[0]([2, 5, 8, 12, 16], 7) is None, 'Searching for a number that is not there should return None'


@case('Uses recursion')
def test_uses_recursion():
    import types
    funcs = [v for k, v in ns.items() if isinstance(v, types.FunctionType) and v.__code__.co_filename == 'solution.py']
    fs = [f for f in funcs if 'search' in f.__name__] or funcs
    f = fs[0]
    names = set(f.__code__.co_names)
    for const in f.__code__.co_consts:
        if hasattr(const, 'co_names'):
            names |= set(const.co_names)
    assert f.__name__ in names or any(g.__name__ in names for g in funcs if g is not f and g.__name__ in f.__code__.co_names), 'The search should call itself on half of the list (recursion)'
