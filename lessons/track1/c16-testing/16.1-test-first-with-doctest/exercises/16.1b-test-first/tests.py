"""Hidden tests for exercise 16.1b, "Test first".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('is_palindrome works')
def test_is_palindrome_works():

    f = ns.get("is_palindrome")
    assert callable(f), "Define a function is_palindrome(text)"
    for text, want in (("racecar", True), ("Racecar", True), ("A man, a plan, a canal: Panama!", True), ("python", False), ("ab", False), ("", True)):
        got = f(text)
        assert got is want, f"is_palindrome({text!r}) should be {want}, but it gave {got!r}"


@case('Examples for both True and False, all passing')
def test_examples_for_both_true_and_false_all_passing():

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

    fails, tries = run_doctests(is_palindrome)
    assert tries >= 4, f"Write at least four >>> examples (found {tries})"
    assert fails == 0, f"{fails} of your doctest examples fail: run the file to see which"
    assert run_doctests(is_palindrome, lambda t: True)[0], "Your examples pass even if the function always says True: add one that should be False"
    assert run_doctests(is_palindrome, lambda t: False)[0], "Your examples pass even if the function always says False: add one that should be True"


@case('The examples cover upper case and punctuation')
def test_the_examples_cover_upper_case_and_punctuation():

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

    assert run_doctests(is_palindrome, lambda t: t == t[::-1])[0], "Add examples with capital letters and punctuation (such as 'Racecar' and 'A man, a plan, a canal: Panama!'), so a version that forgets to ignore them is caught"
