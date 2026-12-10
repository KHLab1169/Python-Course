"""Hidden tests for exercise 10.4c, "Practice: Top scores with heapq".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Top two')
def test_top_two():
    assert top_n({'ada': 90, 'ben': 75, 'cy': 95}, 2) == ['cy', 'ada']


@case('Ties are alphabetical')
def test_ties_are_alphabetical():
    assert top_n({'zoe': 80, 'amy': 80, 'bo': 70}, 2) == ['amy', 'zoe'], 'Equal scores are ordered by name'


@case('n too large or zero')
def test_n_too_large_or_zero():
    s = {'a': 1, 'b': 2}
    assert top_n(s, 10) == ['b', 'a'] and top_n(s, 0) == []


@case('Uses heapq')
def test_uses_heapq():
    assert 'heapq' in code, 'Use the heapq module (nlargest or nsmallest)'
