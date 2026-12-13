"""Hidden tests for exercise A4.1a, "BankAccount".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('deposit and withdraw update the balance')
def test_deposit_and_withdraw_update_the_balance():
    a = BankAccount('Noor', 100)
    a.deposit(50)
    a.withdraw(30)
    assert a.balance() == 120, f'Expected 120 after +50 and -30, got {a.balance()}'


@case('overdrawing raises InsufficientFunds')
def test_overdrawing_raises_insufficientfunds():
    a = BankAccount('Noor', 10)
    try:
        a.withdraw(50)
    except InsufficientFunds:
        pass
    else:
        raise AssertionError('withdraw(50) on a balance of 10 should raise InsufficientFunds')
    assert a.balance() == 10, 'A refused withdrawal must not change the balance'


@case('InsufficientFunds is an Exception subclass')
def test_insufficientfunds_is_an_exception_subclass():
    assert issubclass(InsufficientFunds, Exception), 'InsufficientFunds should inherit from Exception'
