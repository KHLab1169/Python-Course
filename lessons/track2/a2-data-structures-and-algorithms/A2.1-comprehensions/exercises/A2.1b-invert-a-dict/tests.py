"""Hidden tests for exercise A2.1b, "Invert a dict".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Groups keys by value')
def test_groups_keys_by_value():
    assert invert({'a': 1, 'b': 2, 'c': 1}) == {1: ['a', 'c'], 2: ['b']}, 'invert should map each value to a list of its keys'


@case('defaultdict version agrees')
def test_defaultdict_version_agrees():
    d = {'x': 'p', 'y': 'q', 'z': 'p', 'w': 'p'}
    assert dict(invert_dd(d)) == {'p': ['x', 'z', 'w'], 'q': ['y']}, 'invert_dd should give the same result as invert'
