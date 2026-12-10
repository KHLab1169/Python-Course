"""Hidden tests for exercise 6.1c, "Practice: Initials".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Three words')
def test_three_words():
    assert initials('ada king lovelace') == 'A.K.L.', 'initials("ada king lovelace") should be "A.K.L."'


@case('Already capitalised')
def test_already_capitalised():
    assert initials('Grace Hopper') == 'G.H.'


@case('Extra spaces')
def test_extra_spaces():
    assert initials('  alan   turing ') == 'A.T.', 'Extra spaces should be ignored'


@case('Empty name')
def test_empty_name():
    assert initials('') == '' and initials('   ') == '', 'An empty or blank name returns an empty string'
