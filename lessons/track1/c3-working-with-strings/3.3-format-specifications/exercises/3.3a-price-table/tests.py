"""Hidden tests for exercise 3.3a, "Price table".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Three formatted rows')
def test_three_formatted_rows():
    import re
    rows = [l for l in out.splitlines() if re.match(r'^\S.{11}\s*\d+\.\d\d\s*$', l) and re.match(r'^.{12}', l)]
    assert len(rows) >= 3, 'Each row should be a name padded to 12 characters followed by a price with 2 decimals, with nothing else on the line (no brackets or extra symbols before the name or after the price)'


@case('Prices line up on the right')
def test_prices_line_up_on_the_right():
    import re
    rows = [l for l in out.splitlines() if re.match(r'^\S.{11}\s*\d+\.\d\d\s*$', l) and re.match(r'^.{12}', l)]
    assert len(rows) >= 3 and len({len(r.rstrip()) for r in rows}) == 1, 'Right-align the prices so their last digits line up, and keep extra symbols such as brackets off the rows'
