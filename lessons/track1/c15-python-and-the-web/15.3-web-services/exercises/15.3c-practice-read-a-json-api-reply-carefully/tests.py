"""Hidden tests for exercise 15.3c, "Practice: Read a JSON API reply carefully".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('A good reply')
def test_a_good_reply():
    r = summarise('{"city": "Oslo", "days": [{"min": -3, "max": 2}, {"min": -5, "max": 4}]}')
    assert r == {"city": "Oslo", "low": -5, "high": 4}
    assert summarise('{"city": "Rome", "days": [{"min": 11.5, "max": 19.25}]}') == {"city": "Rome", "low": 11.5, "high": 19.25}


@case('Not JSON')
def test_not_json():
    try:
        summarise("<html>Server error</html>")
    except ValueError:
        pass
    else:
        raise AssertionError('text that is not JSON raises ValueError')


@case('Missing or wrong fields')
def test_missing_or_wrong_fields():
    try:
        summarise('{"days": [{"min": 1, "max": 2}]}')
    except ValueError:
        pass
    else:
        raise AssertionError('{"days": [{"min": 1, "max": 2}]} should raise ValueError')
    try:
        summarise('{"city": 7, "days": [{"min": 1, "max": 2}]}')
    except ValueError:
        pass
    else:
        raise AssertionError('{"city": 7, "days": [{"min": 1, "max": 2}]} should raise ValueError')
    try:
        summarise('{"city": "X"}')
    except ValueError:
        pass
    else:
        raise AssertionError('{"city": "X"} should raise ValueError')
    try:
        summarise('{"city": "X", "days": []}')
    except ValueError:
        pass
    else:
        raise AssertionError('{"city": "X", "days": []} should raise ValueError')
    try:
        summarise('[1, 2]')
    except ValueError:
        pass
    else:
        raise AssertionError('[1, 2] should raise ValueError')


@case('Bad days')
def test_bad_days():
    try:
        summarise('{"city": "X", "days": [{"min": 1}]}')
    except ValueError:
        pass
    else:
        raise AssertionError('{"city": "X", "days": [{"min": 1}]} should raise ValueError')
    try:
        summarise('{"city": "X", "days": [{"min": "1", "max": 2}]}')
    except ValueError:
        pass
    else:
        raise AssertionError('{"city": "X", "days": [{"min": "1", "max": 2}]} should raise ValueError')
    try:
        summarise('{"city": "X", "days": [{"min": true, "max": 2}]}')
    except ValueError:
        pass
    else:
        raise AssertionError('{"city": "X", "days": [{"min": true, "max": 2}]} should raise ValueError')
    try:
        summarise('{"city": "X", "days": [3]}')
    except ValueError:
        pass
    else:
        raise AssertionError('{"city": "X", "days": [3]} should raise ValueError')
