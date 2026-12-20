import random
from collections import Counter


def lazy_sort(xs):
    return []


rng = random.Random(1)
for _ in range(100):
    xs = [rng.randint(-3, 3) for _ in range(rng.randint(0, 5))]
    got = lazy_sort(xs)
    assert got == sorted(got)  # sorted: always true here
print("sortedness alone: passed 100 times")

rng = random.Random(1)
for _ in range(100):
    xs = [rng.randint(-3, 3) for _ in range(rng.randint(0, 5))]
    got = lazy_sort(xs)
    if Counter(got) != Counter(xs):
        print("same items: counterexample", xs, "->", got)
        break
