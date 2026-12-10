import timeit
from bisect import bisect_left

for n in [1_000, 10_000, 100_000]:
    setup = f"data = list(range({n})); s = set(data); target = {n - 1}"
    t_list = timeit.timeit("target in data", setup=setup, number=200)
    t_set = timeit.timeit("target in s", setup=setup, number=200)
    print(f"n={n:>7}: set lookup faster than list search: {t_set < t_list}")

sorted_ids = list(range(0, 1_000_000, 3))
i = bisect_left(sorted_ids, 300_000)
print("binary search found", sorted_ids[i], "at index", i, "in about", len(sorted_ids).bit_length(), "steps")