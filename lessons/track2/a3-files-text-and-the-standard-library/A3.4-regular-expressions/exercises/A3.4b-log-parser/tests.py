"""Hidden tests for exercise A3.4b, "Log parser".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Parses a line')
def test_parses_a_line():
    assert parse('2026-10-31 12:00:01 ERROR db: timeout') == {'date': '2026-10-31', 'time': '12:00:01', 'level': 'ERROR', 'source': 'db', 'message': 'timeout'}, 'Expected date, time, level, source (without the colon) and message'


@case('Message with spaces')
def test_message_with_spaces():
    r = parse('2026-10-31 12:00:02 INFO web: GET /health 200')
    assert r and r['message'] == 'GET /health 200', 'The message is everything after source:'


@case('Garbage returns None')
def test_garbage_returns_none():
    assert parse('garbage line') is None, 'A line that does not match should return None'
