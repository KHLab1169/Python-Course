"""Hidden tests for exercise 6.4a, "Average of anything".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Several numbers')
def test_several_numbers():
    assert abs(average(4, 8, 6) - 6) < 1e-9, 'average(4, 8, 6) should be 6'
    assert abs(average(1, 2) - 1.5) < 1e-9, 'average(1, 2) should be 1.5'


@case('One number')
def test_one_number():
    assert average(10) == 10, 'average(10) should be 10'


@case('No numbers gives 0')
def test_no_numbers_gives_0():
    assert average() == 0, 'average() with no arguments should return 0 instead of dividing by zero'
