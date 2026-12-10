"""Hidden tests for exercise 9.6c, "Practice: Count the queens' solutions".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Four queens')
def test_four_queens():
    assert count_solutions(4) == 2


@case('Six and eight')
def test_six_and_eight():
    assert count_solutions(6) == 4 and count_solutions(8) == 92


@case('Small boards')
def test_small_boards():
    assert count_solutions(1) == 1 and count_solutions(2) == 0 and count_solutions(3) == 0
