"""Hidden tests for exercise 7.3c, "Practice: A wallet that protects its balance".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Deposit and withdraw')
def test_deposit_and_withdraw():
    w = Wallet('Ada')
    w.deposit(50)
    w.withdraw(20)
    assert w.balance() == 30 and w.owner == 'Ada'


@case('Cannot overdraw')
def test_cannot_overdraw():
    w = Wallet('Ben')
    w.deposit(10)
    assert w.withdraw(11) is False, 'Withdrawing more than the balance should return False'
    assert w.balance() == 10, 'A refused withdrawal leaves the balance unchanged'


@case('Exact balance')
def test_exact_balance():
    w = Wallet('Cy')
    w.deposit(10)
    w.withdraw(10)
    assert w.balance() == 0


@case('Positive amounts only')
def test_positive_amounts_only():
    w = Wallet('Dee')
    for bad in (0, -5):
        for method in (w.deposit, w.withdraw):
            assert method(bad) is False, f'{method.__name__}({bad}) should return False'
    assert w.balance() == 0


@case('Reports success')
def test_reports_success():
    w = Wallet('Fay')
    assert w.deposit(5) is True and w.withdraw(5) is True, 'A deposit or withdrawal that works returns True'


@case('Private attribute')
def test_private_attribute():
    w = Wallet('Eve')
    w.deposit(5)
    assert w._balance == 5, 'Keep the balance in self._balance'
