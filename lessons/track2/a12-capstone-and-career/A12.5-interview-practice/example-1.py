def two_sum_brute(nums, target):
    """O(n^2) time, O(1) space: try every pair."""
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return i, j
    return None

def two_sum(nums, target):
    """O(n) time, O(n) space: remember what we have seen."""
    seen = {}
    for i, x in enumerate(nums):
        if target - x in seen:
            return seen[target - x], i
        seen[x] = i
    return None

cases = [([2, 7, 11, 15], 9), ([3, 3], 6), ([1, 2, 3], 100), ([], 0), ([-4, 10, 5, 9], 5)]
for nums, target in cases:
    assert two_sum(nums, target) == two_sum_brute(nums, target)
    print(f"{str(nums):18} target {target:>3} -> {two_sum(nums, target)}")