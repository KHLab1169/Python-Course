"""Hidden tests for exercise 2.1a, "Month names".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('10 is October', stdin='10\n')
def test_10_is_october():
    assert 'October' in out, 'Month 10 should be October'


@case('1 is January', stdin='1\n')
def test_1_is_january():
    assert 'January' in out, 'Month 1 should be January'


@case('12 is December', stdin='12\n')
def test_12_is_december():
    assert 'December' in out, 'Month 12 should be December'
