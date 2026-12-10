"""Hidden tests for exercise A1.1b, "Compound interest in the REPL".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('1000 at 5% for 10 years')
def test_1000_at_5_for_10_years():
    assert abs(balance(1000, 5, 10) - 1647.01) < 0.01, 'balance(1000, 5, 10) should be about 1647.01'


@case('Zero interest keeps the principal')
def test_zero_interest_keeps_the_principal():
    assert abs(balance(500, 0, 3) - 500) < 1e-9, 'With 0% interest the balance should stay 500'


@case('Yearly compounding')
def test_yearly_compounding():
    assert abs(balance(1000, 10, 2, periods_per_year=1) - 1210) < 0.01, 'balance(1000, 10, 2, periods_per_year=1) should be 1210'
