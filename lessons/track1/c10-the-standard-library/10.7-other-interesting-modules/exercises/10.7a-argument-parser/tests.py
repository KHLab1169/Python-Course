"""Hidden tests for exercise 10.7a, "Argument parser".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Greets by name', argv=['Ada'])
def test_greets_by_name():
    assert 'Ada' in out and 'ADA' not in out, 'With just a name, greet normally: Hello, Ada!'


@case('--shout uses capitals', argv=['Ada', '--shout'])
def test_shout_uses_capitals():
    assert 'ADA' in out, 'With --shout, print the greeting in capital letters'
