"""Hidden tests for exercise 6.3c, "Practice: Formatting money with defaults".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Defaults')
def test_defaults():
    assert money(1234.5) == '$1,234.50', 'money(1234.5) should be "$1,234.50"'


@case('Currency and decimals')
def test_currency_and_decimals():
    assert money(12, currency='€', decimals=0) == '€12'


@case('Suffix')
def test_suffix():
    assert money(15, suffix='per month') == '$15.00 per month', 'Put one space before the suffix'


@case('Zero and keyword order')
def test_zero_and_keyword_order():
    assert money(0) == '$0.00'
    assert money(9.999, suffix='each', decimals=1, currency='£') == '£10.0 each'
