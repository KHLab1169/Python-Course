"""Hidden tests for exercise 5.7a, "Squares".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Squares 1 to 100')
def test_squares_1_to_100():
    assert any(v == [1, 4, 9, 16, 25, 36, 49, 64, 81, 100] for v in ns.values()), 'The squares of 1 to 10 are [1, 4, 9, ..., 100]'


@case('Even squares')
def test_even_squares():
    assert any(v == [4, 16, 36, 64, 100] for v in ns.values()), 'The even squares are [4, 16, 36, 64, 100]'
