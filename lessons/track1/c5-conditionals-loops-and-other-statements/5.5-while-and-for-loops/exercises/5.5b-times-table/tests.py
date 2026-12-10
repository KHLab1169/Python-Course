"""Hidden tests for exercise 5.5b, "Times table".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('All twelve lines')
def test_all_twelve_lines():
    import re
    for n in range(1, 13):
        assert re.search(rf'\b{n}\b.*\b{n * 7}\b', out), f'Missing the line for {n} x 7 = {n * 7}'


@case('Columns line up')
def test_columns_line_up():
    import re
    rows = [l.rstrip() for l in out.splitlines() if re.search(r'\d', l)]
    assert len(rows) >= 12 and len({len(r) for r in rows[-12:]}) == 1, 'Pad the numbers (for example {n:>2}) so every line has the same width'
