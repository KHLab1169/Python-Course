"""Hidden tests for exercise 5.3b, "Leap year".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('2024 is a leap year', stdin='2024\n')
def test_2024_is_a_leap_year():
    low = out.lower()
    neg = ('not' in low) or ("n't" in low) or ('false' in low)
    assert not neg, '2024 is a leap year'


@case('1900 is not', stdin='1900\n')
def test_1900_is_not():
    low = out.lower()
    neg = ('not' in low) or ("n't" in low) or ('false' in low)
    assert neg, '1900 is a century not divisible by 400, so it is not a leap year'


@case('2000 is a leap year', stdin='2000\n')
def test_2000_is_a_leap_year():
    low = out.lower()
    neg = ('not' in low) or ("n't" in low) or ('false' in low)
    assert not neg, '2000 is divisible by 400, so it is a leap year'


@case('2023 is not', stdin='2023\n')
def test_2023_is_not():
    low = out.lower()
    neg = ('not' in low) or ("n't" in low) or ('false' in low)
    assert neg, '2023 is not a leap year'
