"""Hidden tests for exercise A1.3a, "Leap year".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('1900 is not a leap year')
def test_1900_is_not_a_leap_year():
    assert is_leap(1900) is False, '1900 is a century not divisible by 400, so not a leap year'


@case('2000 is a leap year')
def test_2000_is_a_leap_year():
    assert is_leap(2000) is True, '2000 is divisible by 400, so it is a leap year'


@case('2024 and 2100')
def test_2024_and_2100():
    assert is_leap(2024) is True, '2024 is a leap year'
    assert is_leap(2100) is False, '2100 is not a leap year'
    assert is_leap(2023) is False, '2023 is not a leap year'
