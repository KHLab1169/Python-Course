"""Hidden tests for exercise 6.6d, "Practice: Flatten any nesting".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Nested numbers')
def test_nested_numbers():
    assert flatten([1, [2, [3, 4]], 5]) == [1, 2, 3, 4, 5]


@case('Empty lists vanish')
def test_empty_lists_vanish():
    assert flatten([[], [[]]]) == [] and flatten([]) == []


@case('Strings and tuples are values')
def test_strings_and_tuples_are_values():
    assert flatten(['ab', (1, 2)]) == ['ab', (1, 2)], 'Only lists are flattened; strings and tuples stay as values'


@case('Deep nesting')
def test_deep_nesting():
    assert flatten([[[[[7]]]], 8]) == [7, 8]
