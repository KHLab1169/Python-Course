"""Hidden tests for exercise 8.4x, "Weekly challenge: An average that survives bad data".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Skips bad items')
def test_skips_bad_items():
    assert safe_average(['3', 'x', '4.5', '']) == 3.75


@case('Numbers and text')
def test_numbers_and_text():
    assert safe_average([10, '20']) == 15.0


@case('Nothing valid')
def test_nothing_valid():
    try:
        safe_average(['n/a'])
    except ValueError as e:
        assert str(e) == 'no valid numbers', str(e)
    else:
        raise AssertionError('Expected ValueError for no valid numbers')


@case('Empty list')
def test_empty_list():
    try:
        safe_average([])
    except ValueError as e:
        assert str(e) == 'no valid numbers', 'Raise ValueError("no valid numbers"), not ' + repr(e)
    else:
        raise AssertionError('Expected ValueError for an empty list')
