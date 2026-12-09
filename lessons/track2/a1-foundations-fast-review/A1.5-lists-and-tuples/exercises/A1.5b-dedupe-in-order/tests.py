"""Hidden tests for exercise A1.5b, "Dedupe in order".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Keeps first-seen order')
def test_keeps_first_seen_order():
    assert dedupe([3, 1, 3, 2, 1]) == [3, 1, 2], 'dedupe([3, 1, 3, 2, 1]) should be [3, 1, 2]'


@case('Works with unhashable items')
def test_works_with_unhashable_items():
    assert dedupe([[1, 2], [3], [1, 2]]) == [[1, 2], [3]], 'dedupe should also handle lists of lists'


@case('Fast version')
def test_fast_version():
    assert dedupe_hashable(['b', 'a', 'b', 'c', 'a']) == ['b', 'a', 'c'], 'dedupe_hashable should keep first-seen order too'
