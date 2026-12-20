import random
from collections import Counter


def check_sort(sort):
    """Raise AssertionError if sort(xs) isn't a correct ascending sort of xs. Never changes xs."""
    rng = random.Random(0)
    for _ in range(500):
        xs = [rng.randint(-10**9, 10**9) for _ in range(rng.randint(1, 15))]
        original = list(xs)
        got = sort(list(xs))
        assert all(a <= b for a, b in zip(got, got[1:])), f"not in order: {got} for {original}"
        assert Counter(got) == Counter(original), f"items changed: {got} for {original}"


if __name__ == "__main__":
    check_sort(sorted)
    print("sorted passes")
