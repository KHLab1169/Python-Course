"""Hidden tests for exercise 9.6a, "Conflict check".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Same column')
def test_same_column():
    assert conflict((1, 3, 0), 1) is True, 'conflict((1, 3, 0), 1) should be True: same column as the first queen'


@case('Diagonal')
def test_diagonal():
    assert conflict((0,), 1) is True, 'conflict((0,), 1) should be True: diagonal to the queen above'
    assert conflict((1, 3, 0), 3) is True, 'conflict((1, 3, 0), 3) should be True'
    assert conflict((1,), 0) is True, 'conflict((1,), 0) should be True: a queen down and to the left is on a diagonal too (use abs())'


@case('Safe squares')
def test_safe_squares():
    assert conflict((1, 3, 0), 2) is False, 'conflict((1, 3, 0), 2) should be False'
    assert conflict((), 0) is False, 'An empty board has no conflicts'
