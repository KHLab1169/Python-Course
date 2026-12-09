import random
from collections import deque


def window_max(nums, k):
    if k <= 0:
        raise ValueError("k must be positive")
    dq = deque()      # indexes; their values decrease from left to right
    result = []
    for i, x in enumerate(nums):
        while dq and nums[dq[-1]] <= x:
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()
        if i >= k - 1:
            result.append(nums[dq[0]])
    return result


def window_max_brute(nums, k):
    return [max(nums[i:i + k]) for i in range(len(nums) - k + 1)]


if __name__ == "__main__":
    print(window_max([1, 3, -1, -3, 5, 3, 6, 7], 3))
    for _ in range(500):
        nums = [random.randint(-20, 20) for _ in range(random.randint(1, 30))]
        k = random.randint(1, len(nums))
        assert window_max(nums, k) == window_max_brute(nums, k)
    print("matches brute force on 500 random cases")