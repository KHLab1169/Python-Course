"""Hidden tests for exercise 5.6b, "Find the first".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Finds 49')
def test_finds_49():
    assert '49' in out, '49 is the first number divisible by 7'


@case('Stops at the first one')
def test_stops_at_the_first_one():
    assert '63' not in out, 'Stop looking after the first match (break), so 63 should not be printed'
    lines = [l for l in out.splitlines() if l.strip()]
    assert len(lines) == 1, 'When a number is found, print only that line. The else belongs to the for loop (not the if), so it runs only when no number matched. You printed: ' + ' / '.join(lines)
