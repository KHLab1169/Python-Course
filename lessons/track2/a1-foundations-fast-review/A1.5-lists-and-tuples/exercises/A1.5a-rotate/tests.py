"""Hidden tests for exercise A1.5a, "Rotate".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Rotate by 2')
def test_rotate_by_2():
    assert rotate_right([1, 2, 3, 4, 5], 2) == [4, 5, 1, 2, 3], 'rotate_right([1,2,3,4,5], 2) should be [4, 5, 1, 2, 3]'


@case('k larger than the length')
def test_k_larger_than_the_length():
    assert rotate_right([1, 2, 3, 4, 5], 7) == [4, 5, 1, 2, 3], 'Rotating 5 items by 7 is the same as rotating by 2'


@case('Negative k and empty list')
def test_negative_k_and_empty_list():
    assert rotate_right([1, 2, 3, 4, 5], -1) == [2, 3, 4, 5, 1], 'A negative k rotates left'
    assert rotate_right([], 3) == [], 'An empty list stays empty'


@case('Original list untouched')
def test_original_list_untouched():
    d = [1, 2, 3]
    rotate_right(d, 1)
    assert d == [1, 2, 3], 'Return a new list; do not change the one passed in'
