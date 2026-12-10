"""Hidden tests for exercise 8.4c, "Practice: Safe nested lookups".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Nested key')
def test_nested_key():
    assert get_path({'user': {'name': 'Ada'}}, 'user.name') == 'Ada'


@case('List index')
def test_list_index():
    assert get_path({'user': {'emails': ['a@x.org', 'b@x.org']}}, 'user.emails.1') == 'b@x.org'


@case('Missing key')
def test_missing_key():
    assert get_path({'user': {}}, 'user.name', '?') == '?' and get_path({}, 'a.b') is None


@case('Bad index and wrong type')
def test_bad_index_and_wrong_type():
    d = {'items': [1, 2], 'n': 5}
    assert get_path(d, 'items.9', 'none') == 'none', 'An index past the end returns default'
    assert get_path(d, 'n.x', 'none') == 'none', 'Looking inside a number returns default'
