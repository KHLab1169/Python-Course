"""Hidden tests for exercise A3.Pa, "Parse".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Counts levels', setup="open('app.log', 'w').write('2026-10-31 09:00:01 INFO web: GET / 200\\n'\n'2026-10-31 09:00:02 ERROR db: timeout\\n'\n'### corrupted ###\\n'\n'2026-10-31 09:00:30 ERROR db: timeout\\n'\n'2026-10-31 09:01:05 WARNING cache: slow\\n'\n'\\n'\n'2026-10-31 10:15:00 ERROR auth: token expired\\n'\n'2026-10-31 10:15:09 INFO web: GET /a 200\\n')")
def test_counts_levels():
    levels, parsed, malformed = scan('app.log')
    assert dict(levels) == {'INFO': 2, 'ERROR': 3, 'WARNING': 1}, 'Expected INFO 2, ERROR 3, WARNING 1'


@case('Parsed and malformed lines', setup="open('app.log', 'w').write('2026-10-31 09:00:01 INFO web: GET / 200\\n'\n'2026-10-31 09:00:02 ERROR db: timeout\\n'\n'### corrupted ###\\n'\n'2026-10-31 09:00:30 ERROR db: timeout\\n'\n'2026-10-31 09:01:05 WARNING cache: slow\\n'\n'\\n'\n'2026-10-31 10:15:00 ERROR auth: token expired\\n'\n'2026-10-31 10:15:09 INFO web: GET /a 200\\n')")
def test_parsed_and_malformed_lines():
    levels, parsed, malformed = scan('app.log')
    assert parsed == 6 and malformed == 1, 'Expected 6 parsed lines and 1 malformed (blank lines are skipped)'
