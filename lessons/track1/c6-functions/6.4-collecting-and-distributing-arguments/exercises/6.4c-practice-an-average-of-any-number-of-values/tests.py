"""Hidden tests for exercise 6.4c, "Practice: An average of any number of values".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Four values')
def test_four_values():
    assert average(1, 2, 3, 4) == 2.5


@case('Rounding')
def test_rounding():
    assert average(1, 2, 2, ndigits=2) == 1.67, 'average(1, 2, 2, ndigits=2) should be 1.67'


@case('No values')
def test_no_values():
    assert average() is None, 'With no values, return None'


@case('ndigits=0 still rounds')
def test_ndigits_0_still_rounds():
    assert average(1, 2, ndigits=0) == 2.0, 'ndigits=0 means round to 0 decimals, not no rounding'


@case('Spreading a list')
def test_spreading_a_list():
    scores = [10, 20, 30]
    assert average(*scores) == 20
