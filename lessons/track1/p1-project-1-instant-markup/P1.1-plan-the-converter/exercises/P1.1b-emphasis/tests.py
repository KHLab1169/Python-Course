"""Hidden tests for exercise P1.1b, "Emphasis".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('One word')
def test_one_word():
    assert emphasise("This is *very* important.") == "This is <em>very</em> important."


@case('Two words stay apart')
def test_two_words_stay_apart():
    got = emphasise("Both *this* and *that*.")
    assert got == "Both <em>this</em> and <em>that</em>.", f"emphasise('Both *this* and *that*.') gave {got!r}: match as little as possible with .+?"


@case('No asterisks')
def test_no_asterisks():
    assert emphasise("no stars here") == "no stars here"
