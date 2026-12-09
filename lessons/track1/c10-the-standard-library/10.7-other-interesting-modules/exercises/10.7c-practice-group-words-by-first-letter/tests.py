"""Hidden tests for exercise 10.7c, "Practice: Group words by first letter".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Groups and sorts')
def test_groups_and_sorts():
    assert group_by_letter(['banana', 'Apple', 'avocado', 'cherry']) == {'a': ['Apple', 'avocado'], 'b': ['banana'], 'c': ['cherry']}


@case('Keys in order, plain dict')
def test_keys_in_order_plain_dict():
    r = group_by_letter(['zeta', 'alpha', 'mu'])
    assert list(r) == ['a', 'm', 'z'] and type(r) is dict, 'Return a plain dict with keys in alphabetical order'


@case('Empty input and empty words')
def test_empty_input_and_empty_words():
    assert group_by_letter([]) == {} and group_by_letter(['', 'x']) == {'x': ['x']}


@case('Uses defaultdict')
def test_uses_defaultdict():
    assert 'defaultdict' in code
