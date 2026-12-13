"""Hidden tests for exercise 7.3b, "Hidden balance".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Balance is stored as _balance')
def test_balance_is_stored_as_balance():
    def make(cls, *options):
        for args in options:
            try:
                return cls(*args)
            except TypeError:
                pass
        raise AssertionError('Could not create a ' + cls.__name__ + ' with any of these arguments: ' + ', '.join(map(repr, options)))
    a = make(Account, ('Noor', 100), (100,), ('Noor',), ())
    assert hasattr(a, '_balance'), 'Store the balance in self._balance'


@case('get_balance returns it')
def test_get_balance_returns_it():
    def make(cls, *options):
        for args in options:
            try:
                return cls(*args)
            except TypeError:
                pass
        raise AssertionError('Could not create a ' + cls.__name__ + ' with any of these arguments: ' + ', '.join(map(repr, options)))
    a = make(Account, ('Noor', 100), (100,), ('Noor',), ())
    assert a.get_balance() == a._balance, 'get_balance() should return self._balance'
    if hasattr(a, 'deposit'):
        capture(a.deposit, 25)
        assert a.get_balance() == a._balance, 'get_balance() should reflect deposits'
