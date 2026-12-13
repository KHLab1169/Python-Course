"""Hidden tests for exercise 7.2b, "Bank account".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('deposit and withdraw change the balance')
def test_deposit_and_withdraw_change_the_balance():
    def make(cls, *options):
        for args in options:
            try:
                return cls(*args)
            except TypeError:
                pass
        raise AssertionError('Could not create a ' + cls.__name__ + ' with any of these arguments: ' + ', '.join(map(repr, options)))
    a = make(Account, ('Noor', 100), (100,), ('Noor',), ())
    start = a.balance
    capture(a.deposit, 50)
    assert a.balance == start + 50, 'deposit(50) should add 50 to balance'
    capture(a.withdraw, 30)
    assert a.balance == start + 20, 'withdraw(30) should take 30 from balance'


@case('Refuses a withdrawal that is too big')
def test_refuses_a_withdrawal_that_is_too_big():
    def make(cls, *options):
        for args in options:
            try:
                return cls(*args)
            except TypeError:
                pass
        raise AssertionError('Could not create a ' + cls.__name__ + ' with any of these arguments: ' + ', '.join(map(repr, options)))
    a = make(Account, ('Noor', 100), (100,), ('Noor',), ())
    capture(a.deposit, 10)
    before = a.balance
    try:
        capture(a.withdraw, before + 1000)
    except Exception:
        pass
    assert a.balance == before, 'A withdrawal larger than the balance should be refused and leave the balance unchanged'
