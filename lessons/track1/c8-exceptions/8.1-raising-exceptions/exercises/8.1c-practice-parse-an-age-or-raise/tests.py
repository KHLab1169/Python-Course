"""Hidden tests for exercise 8.1c, "Practice: Parse an age, or raise".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Valid ages')
def test_valid_ages():
    assert parse_age('42') == 42 and parse_age(' 7 ') == 7
    assert parse_age('0') == 0 and parse_age('150') == 150, '0 and 150 are both valid'


@case('Not a number')
def test_not_a_number():
    for bad in ('forty', '12.5', ''):
        try:
            parse_age(bad)
        except ValueError as e:
            assert 'whole number' in str(e), f'The message for {bad!r} should mention a whole number, got: {e}'
        else:
            raise AssertionError(f'parse_age({bad!r}) should raise ValueError')


@case('Out of range')
def test_out_of_range():
    for bad in ('-1', '151'):
        try:
            parse_age(bad)
        except ValueError as e:
            assert 'between 0 and 150' in str(e), f'The message for {bad!r} should say between 0 and 150, got: {e}'
        else:
            raise AssertionError(f'parse_age({bad!r}) should raise ValueError')
