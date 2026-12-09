"""Hidden tests for exercise 5.2b, "First and rest".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('First and last')
def test_first_and_last():
    vals = [v for k, v in ns.items() if not k.startswith('__')]
    assert 72 in vals and 79 in vals, 'Unpack the first score (72) and the last score (79)'


@case('The middle')
def test_the_middle():
    assert any(v == [88, 95, 61] for v in ns.values()), 'The starred name should collect [88, 95, 61]'
