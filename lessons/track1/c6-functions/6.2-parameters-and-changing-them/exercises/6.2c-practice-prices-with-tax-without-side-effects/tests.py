"""Hidden tests for exercise 6.2c, "Practice: Prices with tax, without side effects".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Adds 15%')
def test_adds_15():
    assert with_tax([10, 20], 15) == [11.5, 23.0], 'with_tax([10, 20], 15) should be [11.5, 23.0]'


@case('Zero rate')
def test_zero_rate():
    assert with_tax([4.99], 0) == [4.99]


@case('Empty list')
def test_empty_list():
    assert with_tax([], 10) == []


@case('Original list unchanged')
def test_original_list_unchanged():
    prices = [10, 20, 30]
    result = with_tax(prices, 10)
    assert prices == [10, 20, 30], 'with_tax must not change the list it was given'
    assert result is not prices, 'Return a new list, not the same one'
