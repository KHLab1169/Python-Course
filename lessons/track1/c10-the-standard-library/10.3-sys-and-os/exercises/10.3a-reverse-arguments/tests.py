"""Hidden tests for exercise 10.3a, "Reverse arguments".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Reverses three arguments', argv=['one', 'two', 'three'])
def test_reverses_three_arguments():
    words = [t for t in out.split() if t in {'one', 'two', 'three', 'solution.py'}]
    assert words == ['three', 'two', 'one'], 'With arguments one two three, print three two one (leave out the script name)'


@case('Reverses two arguments', argv=['alpha', 'beta'])
def test_reverses_two_arguments():
    words = [t for t in out.split() if t in {'alpha', 'beta', 'solution.py'}]
    assert words == ['beta', 'alpha'], 'With arguments alpha beta, print beta alpha'
