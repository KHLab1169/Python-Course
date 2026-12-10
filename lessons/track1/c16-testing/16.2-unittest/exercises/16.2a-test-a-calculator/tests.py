"""Hidden tests for exercise 16.2a, "Test a calculator".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Your tests pass on the calculator')
def test_your_tests_pass_on_the_calculator():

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

    r = run_tests()
    assert r.testsRun >= 3, f"Write at least three test methods (names starting with test_); found {r.testsRun}"
    assert r.wasSuccessful(), "Some of your tests fail on the correct calculator: " + "; ".join(str(t) for t, _ in (r.failures + r.errors)[:3])


@case('Your tests catch a broken add, subtract or divide')
def test_your_tests_catch_a_broken_add_subtract_or_divide():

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

    broken = {
        "add": ("add", lambda a, b: a + b + 1),
        "subtract": ("subtract", lambda a, b: b - a),
        "divide": ("divide", lambda a, b: a * b),
    }
    for label, (name, fake) in broken.items():
        r = run_tests({name: fake})
        assert not r.wasSuccessful(), f"Your tests still pass when {label} is broken: add a test that checks {label} gives the right answer"


@case('Your tests check dividing by zero')
def test_your_tests_check_dividing_by_zero():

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

    r = run_tests({"divide": lambda a, b: (a / b) if b else 0})
    assert not r.wasSuccessful(), "Your tests still pass when divide(5, 0) quietly returns 0: test it with  with self.assertRaises(ZeroDivisionError):"
