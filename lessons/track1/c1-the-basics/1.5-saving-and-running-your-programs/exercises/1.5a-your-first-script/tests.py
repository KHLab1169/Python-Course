"""Hidden tests for exercise 1.5a, "Your first script".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Greets Sam', stdin='Sam\n')
def test_greets_sam():
    assert 'Sam' in out and 'hello' in out.lower(), 'Typing Sam should print a greeting that includes Sam'


@case('Greets Noor', stdin='Noor\n')
def test_greets_noor():
    assert 'Noor' in out, 'The greeting should use whatever name is typed'
