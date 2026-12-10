"""Hidden tests for exercise 16.1a, "Square with doctest".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('square works')
def test_square_works():

    assert callable(ns.get("square")), "Define a function square(x)"
    for x, want in ((3, 9), (-4, 16), (0, 0), (1.5, 2.25)):
        got = square(x)
        assert got == want, f"square({x}) should be {want}, but it gave {got}"


@case('At least three doctest examples, all passing')
def test_at_least_three_doctest_examples_all_passing():

    import doctest
    def run_doctests(func, replacement=None):
        """Run the examples in func's docstring; replacement stands in for the function, to see if the tests notice."""
        globs = dict(ns)
        if replacement is not None:
            globs[func.__name__] = replacement
        tests = doctest.DocTestFinder().find(func, func.__name__, globs=globs)
        runner = doctest.DocTestRunner(verbose=False)
        for t in tests:
            capture(runner.run, t)
        return runner.failures, runner.tries

    fails, tries = run_doctests(square)
    assert tries >= 3, f"Add at least three >>> examples to the docstring (found {tries})"
    assert fails == 0, f"{fails} of your doctest examples fail: run the file to see which"


@case('The examples would catch the x * 2 mistake')
def test_the_examples_would_catch_the_x_2_mistake():

    import doctest
    def run_doctests(func, replacement=None):
        """Run the examples in func's docstring; replacement stands in for the function, to see if the tests notice."""
        globs = dict(ns)
        if replacement is not None:
            globs[func.__name__] = replacement
        tests = doctest.DocTestFinder().find(func, func.__name__, globs=globs)
        runner = doctest.DocTestRunner(verbose=False)
        for t in tests:
            capture(runner.run, t)
        return runner.failures, runner.tries

    fails, _ = run_doctests(square, lambda x: x * 2)
    assert fails, "Your examples all still pass when square returns x * 2. Add an example where x * 2 and x * x differ, such as square(3)"
    fails, _ = run_doctests(square, lambda x: abs(x) * x)
    assert fails, "Add an example with a negative number, such as square(-4), so a wrong sign would be caught"
