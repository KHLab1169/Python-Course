"""Hidden tests for exercise 9.2a, "Arithmetic sequence".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Computes values')
def test_computes_values():
    classes = [v for k, v in ns.items() if isinstance(v, type) and getattr(v, '__module__', '') in ('solution', '__main__')]
    cls = ns.get('ArithmeticSequence') or next(c for c in classes if hasattr(c, '__getitem__'))
    s = cls(1, 2)
    assert [s[0], s[1], s[4]] == [1, 3, 9], 'With start 1 and step 2, positions 0, 1 and 4 should be 1, 3 and 9'


@case('Works for huge positions')
def test_works_for_huge_positions():
    classes = [v for k, v in ns.items() if isinstance(v, type) and getattr(v, '__module__', '') in ('solution', '__main__')]
    cls = ns.get('ArithmeticSequence') or next(c for c in classes if hasattr(c, '__getitem__'))
    s = cls(1, 2)
    assert s[1000000] == 2000001, 'Compute the value from the position instead of storing a list: s[1000000] should be 2000001'


@case('Single positions can be changed')
def test_single_positions_can_be_changed():
    classes = [v for k, v in ns.items() if isinstance(v, type) and getattr(v, '__module__', '') in ('solution', '__main__')]
    cls = ns.get('ArithmeticSequence') or next(c for c in classes if hasattr(c, '__setitem__'))
    s = cls(1, 2)
    s[4] = 100
    assert s[4] == 100, 'After s[4] = 100, s[4] should be 100'
    assert s[5] == 11, 'Other positions should be unchanged: s[5] is still 11'
