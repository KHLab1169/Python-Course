"""Hidden tests for exercise 16.1c, "Practice: Examples that test themselves".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Slugs')
def test_slugs():
    assert slugify("Hello, World!") == "hello-world"
    assert slugify("  Python 3.14 is out  ") == "python-3-14-is-out"
    assert slugify("Café crème") == "café-crème"
    assert slugify("a--b__c") == "a-b-c"


@case('Nothing left')
def test_nothing_left():
    assert slugify("!!!") == ""
    assert slugify("") == ""


@case('At least three examples in the docstring')
def test_at_least_three_examples_in_the_docstring():
    import doctest
    examples = doctest.DocTestFinder().find(slugify)[0].examples
    assert len(examples) >= 3, f"write at least three >>> examples in the docstring (found {len(examples)})"
    assert any(e.want.strip() in ("''", '""') for e in examples), "include an example whose result is the empty string"


@case('The examples pass')
def test_the_examples_pass():
    import doctest, io
    test = doctest.DocTestFinder().find(slugify, globs={"slugify": slugify})[0]
    report = io.StringIO()
    runner = doctest.DocTestRunner(verbose=False)
    runner.run(test, out=report.write)
    assert runner.tries >= 3, "write at least three >>> examples"
    assert runner.failures == 0, "a docstring example fails:\n" + report.getvalue()[-600:]
