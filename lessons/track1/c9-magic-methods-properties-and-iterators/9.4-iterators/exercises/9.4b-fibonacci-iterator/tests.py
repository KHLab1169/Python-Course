"""Hidden tests for exercise 9.4b, "Fibonacci iterator".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Produces Fibonacci numbers')
def test_produces_fibonacci_numbers():
    classes = [v for k, v in ns.items() if isinstance(v, type) and getattr(v, '__module__', '') in ('solution', '__main__')]
    import itertools
    cls = ns.get('Fibonacci') or next(c for c in classes if hasattr(c, '__next__'))
    first = list(itertools.islice(cls(), 10))
    assert first in ([0, 1, 1, 2, 3, 5, 8, 13, 21, 34], [1, 1, 2, 3, 5, 8, 13, 21, 34, 55]), 'The first ten values should be 0, 1, 1, 2, 3, 5, 8, 13, 21, 34'


@case('Stops after passing 1000')
def test_stops_after_passing_1000():
    assert '987' in out or '1597' in out, 'Loop until a number goes over 1000 and print the numbers (987 is the last one under 1000)'
