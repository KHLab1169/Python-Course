"""Hidden tests for exercise 3.5a, "Clean answers".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case("'  YES ' counts as yes", stdin='  YES \n')
def test_yes_counts_as_yes():
    assert 'True' in out, 'Spaces and capitals should not matter: "  YES " is a yes'


@case("'y' counts as yes", stdin='y\n')
def test_y_counts_as_yes():
    assert 'True' in out, '"y" should count as yes'


@case("'No' is not yes", stdin='No\n')
def test_no_is_not_yes():
    assert 'False' in out, '"No" is not a yes'
