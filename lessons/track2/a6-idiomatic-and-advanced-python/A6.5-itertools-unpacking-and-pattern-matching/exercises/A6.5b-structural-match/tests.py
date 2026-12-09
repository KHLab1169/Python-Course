"""Hidden tests for exercise A6.5b, "Structural match".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('move tuples')
def test_move_tuples():
    r = handle(('move', 3, 4))
    assert '3' in r and '4' in r and 'move' in r.lower() and 'reject' not in r.lower(), "('move', 3, 4) should be accepted"


@case('negative coordinates are rejected')
def test_negative_coordinates_are_rejected():
    r = handle(('move', -1, 4))
    assert r != handle(('move', 1, 4)) and ('reject' in r.lower() or 'invalid' in r.lower() or 'negative' in r.lower()), 'A guard should reject negative coordinates'


@case('click dicts')
def test_click_dicts():
    r = handle({'type': 'click', 'pos': (10, 20)})
    assert 'click' in r.lower() and '10' in r and '20' in r, 'A click dict should report its position'


@case('unknown events')
def test_unknown_events():
    assert 'unknown' in handle({'type': 'scroll'}).lower(), "Anything else should fall through to 'unknown event'"
