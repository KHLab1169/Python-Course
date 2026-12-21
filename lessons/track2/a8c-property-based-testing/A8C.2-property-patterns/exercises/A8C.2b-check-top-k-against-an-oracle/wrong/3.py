import random


def oracle(xs, k):
    return sorted(xs, reverse=True)[:k]


def check_top_k(top_k):
    """Raise AssertionError if top_k(xs, k) ever differs from the k largest items of xs, largest first."""
    rng = random.Random(0)
    for _ in range(1000):
        xs = [rng.randint(-10**9, 10**9) for _ in range(rng.randint(0, 8))]
        k = rng.randint(0, 10)  # sometimes more than len(xs), sometimes 0
        got = top_k(list(xs), k)
        assert list(got) == oracle(xs, k), f"top_k({xs}, {k}) returned {got}, but the {k} largest are {oracle(xs, k)}"


if __name__ == "__main__":
    import heapq

    check_top_k(lambda xs, k: heapq.nlargest(k, xs))
    print("heapq.nlargest passes")
