import bisect
import random


def binary_search(items, target):
    lo, hi = 0, len(items) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def first_index(items, target):
    lo, hi = 0, len(items)          # half-open range [lo, hi)
    while lo < hi:
        mid = (lo + hi) // 2
        if items[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo if lo < len(items) and items[lo] == target else -1


if __name__ == "__main__":
    data = [1, 2, 2, 2, 5, 8, 8, 13]
    assert binary_search(data, 5) == 4 and binary_search(data, 7) == -1
    assert first_index(data, 2) == 1 and first_index(data, 8) == 5
    for _ in range(1000):
        items = sorted(random.randint(0, 20) for _ in range(random.randint(0, 25)))
        t = random.randint(-1, 21)
        i = bisect.bisect_left(items, t)
        expected = i if i < len(items) and items[i] == t else -1
        assert first_index(items, t) == expected
        found = binary_search(items, t)
        assert (found == -1) == (expected == -1) and (found == -1 or items[found] == t)
    print("binary search agrees with bisect on 1000 random cases")