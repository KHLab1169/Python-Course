import random


def dedupe(items):
    seen = set()
    return [x for x in items if not (x in seen or seen.add(x))]


def dedupe_with_set(items):
    return list(set(items))


def small_lists(rng):
    return [rng.randint(0, 5) for _ in range(rng.randint(0, 8))]


def check(func, runs=300, seed=0):
    rng = random.Random(seed)
    for _ in range(runs):
        xs = small_lists(rng)
        got = func(xs)
        assert len(got) == len(set(got)), f"duplicates left in {got} for {xs}"
        assert set(got) == set(xs), f"items lost or added: {got} for {xs}"
        firsts = [x for i, x in enumerate(xs) if x not in xs[:i]]
        assert got == firsts, f"order not kept: {got} for {xs}"
    return "no counterexample"


print("dedupe:", check(dedupe))
try:
    check(dedupe_with_set)
except AssertionError as error:
    print("dedupe_with_set:", error)
