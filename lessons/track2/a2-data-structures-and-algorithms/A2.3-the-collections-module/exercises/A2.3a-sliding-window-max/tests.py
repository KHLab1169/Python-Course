"""Hidden tests for exercise A2.3a, "Sliding window max".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Classic example')
def test_classic_example():
    assert window_max([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7], 'Expected [3, 3, 5, 5, 6, 7]'


@case('Window of 1 and whole list')
def test_window_of_1_and_whole_list():
    assert window_max([4, 2, 9], 1) == [4, 2, 9], 'k=1 returns the list itself'
    assert window_max([4, 2, 9], 3) == [9], 'k equal to the length gives one maximum'


@case('Matches brute force')
def test_matches_brute_force():
    import random
    rng = random.Random(7)
    for _ in range(200):
        nums = [rng.randint(-20, 20) for _ in range(rng.randint(1, 25))]
        k = rng.randint(1, len(nums))
        exp = [max(nums[i:i + k]) for i in range(len(nums) - k + 1)]
        assert window_max(nums, k) == exp, f'Wrong result for nums={nums}, k={k}'
