"""Hidden tests for exercise 16.2b, "setUp".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('A setUp method and passing tests')
def test_a_setup_method_and_passing_tests():

    import unittest, io, sys
    cases = [v for v in ns.values() if isinstance(v, type) and issubclass(v, unittest.TestCase) and v is not unittest.TestCase]
    assert cases, "Write a class that inherits from unittest.TestCase"
    def run_tests(patch=None):
        """Run your tests; patch maps names to stand-in versions (broken on purpose) to see if the tests notice."""
        saved = {}
        targets = [ns] + [m for k, m in list(sys.modules.items()) if getattr(m, "__file__", "") and str(getattr(m, "__file__", "")).startswith(__import__("os").getcwd())]
        for name, fake in (patch or {}).items():
            for t in targets:
                d = t if isinstance(t, dict) else t.__dict__
                if name in d:
                    saved[(id(d), name)] = (d, d[name])
                    d[name] = fake
        try:
            suite = unittest.TestSuite(unittest.defaultTestLoader.loadTestsFromTestCase(c) for c in cases)
            result = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(suite)
        finally:
            for (d, name) in [(v[0], k[1]) for k, v in saved.items()]:
                pass
            for k, (d, old) in saved.items():
                d[k[1]] = old
        return result

    assert any("setUp" in vars(c) for c in cases), "Add a setUp(self) method that creates self.account = Account(...)"
    r = run_tests()
    assert r.testsRun >= 3, f"Write at least three test methods; found {r.testsRun}"
    assert r.wasSuccessful(), "Some of your tests fail on the correct Account: " + "; ".join(str(t) for t, _ in (r.failures + r.errors)[:3])


@case('Your tests catch a broken deposit or withdraw')
def test_your_tests_catch_a_broken_deposit_or_withdraw():

    import unittest, io, sys
    cases = [v for v in ns.values() if isinstance(v, type) and issubclass(v, unittest.TestCase) and v is not unittest.TestCase]
    assert cases, "Write a class that inherits from unittest.TestCase"
    def run_tests(patch=None):
        """Run your tests; patch maps names to stand-in versions (broken on purpose) to see if the tests notice."""
        saved = {}
        targets = [ns] + [m for k, m in list(sys.modules.items()) if getattr(m, "__file__", "") and str(getattr(m, "__file__", "")).startswith(__import__("os").getcwd())]
        for name, fake in (patch or {}).items():
            for t in targets:
                d = t if isinstance(t, dict) else t.__dict__
                if name in d:
                    saved[(id(d), name)] = (d, d[name])
                    d[name] = fake
        try:
            suite = unittest.TestSuite(unittest.defaultTestLoader.loadTestsFromTestCase(c) for c in cases)
            result = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(suite)
        finally:
            for (d, name) in [(v[0], k[1]) for k, v in saved.items()]:
                pass
            for k, (d, old) in saved.items():
                d[k[1]] = old
        return result

    Account = ns["Account"]
    class NoDeposit(Account):
        def deposit(self, amount):
            pass
    class NoWithdraw(Account):
        def withdraw(self, amount):
            pass
    class Overdraft(Account):
        def withdraw(self, amount):
            self.balance -= amount
    for fake, what in ((NoDeposit, "deposit does nothing"), (NoWithdraw, "withdraw does nothing"), (Overdraft, "withdraw lets the balance go below zero")):
        r = run_tests({"Account": fake})
        assert not r.wasSuccessful(), f"Your tests still pass when {what}: add a test for it"
