"""Hidden tests for exercise 3.2a, "Receipt line".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Three receipt lines')
def test_three_receipt_lines():
    assert out.count('Coffee x2 = $7.00') >= 3, 'Print Coffee x2 = $7.00 three times, with two decimals'
