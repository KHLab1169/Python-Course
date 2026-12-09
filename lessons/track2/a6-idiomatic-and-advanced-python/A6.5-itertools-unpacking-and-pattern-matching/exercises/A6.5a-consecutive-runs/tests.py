"""Hidden tests for exercise A6.5a, "Consecutive runs".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('basic runs')
def test_basic_runs():
    assert runs([1, 1, 2, 2, 2, 3]) == [(1, 2), (2, 3), (3, 1)], 'runs([1,1,2,2,2,3]) should be [(1, 2), (2, 3), (3, 1)]'


@case('repeated values are separate runs')
def test_repeated_values_are_separate_runs():
    assert runs([1, 2, 1]) == [(1, 1), (2, 1), (1, 1)], 'Non-adjacent equal values are separate runs'


@case('works on strings')
def test_works_on_strings():
    assert runs('aaabcc') == [('a', 3), ('b', 1), ('c', 2)], "runs('aaabcc') should be [('a', 3), ('b', 1), ('c', 2)]"
