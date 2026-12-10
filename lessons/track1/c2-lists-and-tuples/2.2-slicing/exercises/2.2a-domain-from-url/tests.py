"""Hidden tests for exercise 2.2a, "Domain from URL".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Prints python')
def test_prints_python():
    assert any(line.strip() == 'python' for line in out.splitlines()), 'Print exactly python, taken from the URL with a slice'
