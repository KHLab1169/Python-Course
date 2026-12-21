import random
from collections import Counter


def check_sort(sort):
    rng = random.Random(0)
    xs = [rng.randint(0, 100) for _ in range(5)]
    assert sort(xs) == sorted(sort(xs))
