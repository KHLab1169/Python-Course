"""Hidden tests for exercise A2.4a, "Two sum".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Finds the pair')
def test_finds_the_pair():
    r = two_sum([2, 7, 11, 15], 9)
    assert tuple(r) == (0, 1), 'two_sum([2, 7, 11, 15], 9) should be (0, 1)'


@case('Same number twice')
def test_same_number_twice():
    r = two_sum([3, 3], 6)
    assert tuple(r) == (0, 1), 'two_sum([3, 3], 6) should use two different positions: (0, 1)'
    assert two_sum([3, 4], 6) is None, 'One 3 cannot be used twice'


@case('No pair and brute force')
def test_no_pair_and_brute_force():
    assert two_sum([1, 2], 10) is None, 'Return None when no pair adds up'
    r = two_sum_brute([1, 5, 9, 4], 13)
    assert sorted(r) == [2, 3], 'two_sum_brute([1, 5, 9, 4], 13) should find positions 2 and 3'


@case('Fast on large input')
def test_fast_on_large_input():
    import time
    nums = list(range(20000))
    t = time.perf_counter()
    r = two_sum(nums, 39997)
    assert sorted(r) == [19998, 19999], 'Should find the last two items'
    assert time.perf_counter() - t < 1.0, 'two_sum should be O(n): use a dict of values you have seen'
