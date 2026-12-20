import random


def most_common(xs):
    """Buggy: it forgets to count repeats, so it can return an item that isn't the most common."""
    counts = {}
    for x in xs:
        counts[x] = 1  # bug: should add 1
    return max(counts, key=counts.get) if xs else None


def find(gen, runs=300, seed=0):
    rng = random.Random(seed)
    for attempt in range(1, runs + 1):
        xs = gen(rng)
        if xs and xs.count(most_common(xs)) < max(xs.count(x) for x in xs):
            return f"counterexample after {attempt} tries: {xs}"
    return f"nothing found in {runs} tries"


print("wide range: ", find(lambda rng: [rng.randint(0, 10**9) for _ in range(rng.randint(0, 6))]))
print("small range:", find(lambda rng: [rng.randint(0, 3) for _ in range(rng.randint(0, 6))]))
