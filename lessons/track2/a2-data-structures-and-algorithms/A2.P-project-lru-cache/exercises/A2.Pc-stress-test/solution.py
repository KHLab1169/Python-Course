# stress.py -- save the 2.Pb solution as lru.py in the same folder first.
import random
import time

from lru import LinkedLRU, OrderedLRU


class NaiveLRU:
    """Obviously correct, O(n): a list of [key, value] pairs, oldest first."""

    def __init__(self, capacity):
        self.capacity = capacity
        self.items = []

    def _index(self, key):
        for i, (k, _) in enumerate(self.items):
            if k == key:
                return i
        return -1

    def get(self, key, default=None):
        i = self._index(key)
        if i == -1:
            return default
        pair = self.items.pop(i)
        self.items.append(pair)
        return pair[1]

    def put(self, key, value):
        i = self._index(key)
        if i != -1:
            self.items.pop(i)
        self.items.append([key, value])
        if len(self.items) > self.capacity:
            self.items.pop(0)

    def keys(self):
        return [k for k, _ in self.items]


def make_ops(n, key_space, seed):
    rng = random.Random(seed)
    return [(rng.choice("gp"), rng.randrange(key_space), rng.randrange(1000)) for _ in range(n)]


def run(cache, ops):
    results = []
    for op, key, value in ops:
        if op == "g":
            results.append(cache.get(key))
        else:
            cache.put(key, value)
    return results, cache.keys()


if __name__ == "__main__":
    for seed in range(20):                      # correctness across many sequences
        ops = make_ops(10_000, key_space=50, seed=seed)
        capacity = 1 + seed
        expected = run(NaiveLRU(capacity), ops)
        assert run(OrderedLRU(capacity), ops) == expected
        assert run(LinkedLRU(capacity), ops) == expected
    print("20 random sequences of 10,000 operations: all three caches agree")

    ops = make_ops(10_000, key_space=5_000, seed=99)   # timing with a big cache
    for cls in (NaiveLRU, OrderedLRU, LinkedLRU):
        start = time.perf_counter()
        run(cls(2_000), ops)
        print(f"{cls.__name__:<11}{(time.perf_counter() - start) * 1000:8.1f} ms")