"""Hidden tests for exercise 7.5x, "Weekly challenge: Accounts with a savings subclass".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Deposit and withdraw')
def test_deposit_and_withdraw():
    a = Account('Ada')
    a.deposit(50)
    assert a.withdraw(20) is True
    assert a.balance() == 30


@case('Too large a withdrawal')
def test_too_large_a_withdrawal():
    a = Account('Ada')
    a.deposit(10)
    assert a.withdraw(25) is False, 'withdraw should return False'
    assert a.balance() == 10, 'A refused withdrawal changes nothing'


@case('Interest')
def test_interest():
    s = Savings('Bo', 0.05)
    s.deposit(200)
    s.add_interest()
    assert s.balance() == 210.0, s.balance()


@case('Is an Account')
def test_is_an_account():
    s = Savings('Bo', 0.1)
    assert isinstance(s, Account) and s.owner == 'Bo'
    s.deposit(5)
    assert s.withdraw(5) and s.balance() == 0
