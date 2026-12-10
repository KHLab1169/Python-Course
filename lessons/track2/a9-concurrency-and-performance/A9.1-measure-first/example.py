import random
import timeit

data = [random.random() for _ in range(10_000)]

# Two ways to get the smallest value. Run each 200 times and take the best of 5
# repeats: the minimum is the measurement least disturbed by other programs.
for label, stmt in [("sorted(data)[0]", "sorted(data)[0]"), ("min(data)", "min(data)")]:
    best = min(timeit.repeat(stmt, globals=globals(), number=200, repeat=5))
    print(f"{label:<16} {best / 200 * 1e6:8.1f} us per call")