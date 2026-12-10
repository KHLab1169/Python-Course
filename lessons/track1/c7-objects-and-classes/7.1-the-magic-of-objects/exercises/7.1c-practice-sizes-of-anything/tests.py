"""Hidden tests for exercise 7.1c, "Practice: Sizes of anything".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Built-in types')
def test_built_in_types():
    assert sizes(['abc', [1, 2], {'a': 1}]) == ['str: 3', 'list: 2', 'dict: 1']


@case('Empty strings and tuples')
def test_empty_strings_and_tuples():
    assert sizes(['', (1, 2, 3)]) == ['str: 0', 'tuple: 3']


@case('Any object with a length')
def test_any_object_with_a_length():
    class Box:
        def __len__(self):
            return 7
    assert sizes([Box(), range(4)]) == ['Box: 7', 'range: 4'], 'Any object that has a length works, whatever its type'
