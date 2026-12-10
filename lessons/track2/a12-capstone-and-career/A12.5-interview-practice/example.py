# Problem: does any pair in the list sum to target?
# Say the brute force out loud, give its cost, then improve it.

def has_pair_brute(nums: list[int], target: int) -> bool:   # O(n^2) time, O(1) space
    return any(nums[i] + nums[j] == target
               for i in range(len(nums)) for j in range(i + 1, len(nums)))


def has_pair(nums: list[int], target: int) -> bool:         # O(n) time, O(n) space
    seen: set[int] = set()
    for x in nums:
        if target - x in seen:        # trade memory for time
            return True
        seen.add(x)
    return False


cases = [([3, 8, 1, 5], 9, True), ([3, 8, 1, 5], 7, False), ([], 0, False), ([4, 4], 8, True)]
for nums, target, expected in cases:
    assert has_pair_brute(nums, target) == has_pair(nums, target) == expected
print("both versions agree on", len(cases), "cases, including empty input and duplicates")
