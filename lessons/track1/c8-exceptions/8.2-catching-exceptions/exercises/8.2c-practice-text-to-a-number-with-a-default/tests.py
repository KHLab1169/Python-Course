"""Hidden tests for exercise 8.2c, "Practice: Text to a number, with a default".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Whole number')
def test_whole_number():
    r = to_number('42')
    assert r == 42 and isinstance(r, int), 'to_number("42") should return the int 42'


@case('Decimal')
def test_decimal():
    r = to_number('3.5')
    assert r == 3.5 and isinstance(r, float)


@case('Not a number')
def test_not_a_number():
    assert to_number('abc') is None and to_number('abc', 0) == 0, 'Return the default when neither works'


@case('Spaces and exponents')
def test_spaces_and_exponents():
    r = to_number(' 7 ')
    assert r == 7 and isinstance(r, int)
    assert to_number('1e3') == 1000.0
