"""Hidden tests for exercise 2.4b, "Fix the letters".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Prints the fixed list', stdin=None)
def test_prints_the_fixed_list():
    assert "['p', 'y', 't', 'h', 'o', 'n']" in out, 'Print the fixed list of letters'


@case('List is fixed')
def test_list_is_fixed():
    assert any(v == list('python') for v in ns.values()), 'The list of letters itself should spell python'
