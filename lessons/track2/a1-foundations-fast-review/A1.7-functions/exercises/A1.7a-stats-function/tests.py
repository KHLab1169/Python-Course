"""Hidden tests for exercise A1.7a, "Stats function".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Even number of values')
def test_even_number_of_values():
    r = stats([7, 1, 4, 10])
    assert tuple(r) == (1, 10, 5.5, 5.5), 'stats([7, 1, 4, 10]) should be (1, 10, 5.5, 5.5); the median of an even list is the average of the middle two'


@case('Odd number of values')
def test_odd_number_of_values():
    r = stats([9, 2, 5])
    assert r[3] == 5 and abs(r[2] - 16/3) < 1e-9, 'stats([9, 2, 5]) should have median 5 and mean 5.333...'


@case('Empty list raises ValueError')
def test_empty_list_raises_valueerror():
    try:
        stats([])
    except ValueError:
        pass
    else:
        raise AssertionError('stats([]) should raise ValueError')
