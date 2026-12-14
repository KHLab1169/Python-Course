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
    import re
    # Run again with lists that have no match: a line printed once per number is an else on the if.
    pattern = r'^numbers\s*=\s*\[[^\]]*\]'
    repeated = []
    if re.search(pattern, code, flags=re.M):
        one = rerun(source=re.sub(pattern, 'numbers = [1]', code, count=1, flags=re.M)).splitlines()
        three = rerun(source=re.sub(pattern, 'numbers = [1, 2, 3]', code, count=1, flags=re.M)).splitlines()
        repeated = [l for l in dict.fromkeys(three) if l.strip() and three.count(l) > one.count(l)]
    assert not repeated, 'This line is printed once for every number that does not match, so the else belongs to the if: ' + (repeated or [''])[0] + '. Put the else on the for loop, so it runs only when no number matched.'
