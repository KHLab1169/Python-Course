"""Hidden tests for exercise 2.4a, "Fix the list".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Final list')
def test_final_list():
    target = ['apricot', 'apple', 'blueberry', 'cherry']
    assert any(v == target for v in ns.values()), "The list should end up as ['apricot', 'apple', 'blueberry', 'cherry']"
