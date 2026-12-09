"""Hidden tests for exercise 1.1a, "First words".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Prints the sum 2042')
def test_prints_the_sum_2042():
    assert '2042' in out, 'The sum of 2025 and 17 (2042) should be printed'


@case('Prints two lines')
def test_prints_two_lines():
    assert len(out.strip().splitlines()) >= 2, 'Print your name and the sum on separate lines'
