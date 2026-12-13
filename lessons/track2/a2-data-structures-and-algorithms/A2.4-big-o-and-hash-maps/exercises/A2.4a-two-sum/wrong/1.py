import timeit


def two_sum(nums, target):
    seen = {}                       # value -> index
    for i, x in enumerate(nums):
        seen[x] = i
        j = seen.get(target - x)
        if j is not None:
            return j, i
    return None


def two_sum_brute(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return i, j
    return None


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum([3, 3], 6) == (0, 1)
    assert two_sum([1, 2], 10) is None

    nums = list(range(3000))
    target = nums[-1] + nums[-2]    # worst case: the pair is at the very end
    assert two_sum(nums, target) == two_sum_brute(nums, target)
    fast = timeit.timeit(lambda: two_sum(nums, target), number=10) / 10
    slow = timeit.timeit(lambda: two_sum_brute(nums, target), number=1)
    print(f"dict: {fast * 1000:.2f} ms   brute force: {slow * 1000:.0f} ms   ({slow / fast:.0f}x)")
