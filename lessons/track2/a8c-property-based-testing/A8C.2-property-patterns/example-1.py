import random


def slow_unique_sums(xs):
    return sorted(a + b for i, a in enumerate(xs) for b in xs[i + 1 :])


def fast_unique_sums(xs):
    return sorted({a + b for i, a in enumerate(xs) for b in xs[i + 1 :]})  # the set drops repeats


rng = random.Random(2)
for attempt in range(1, 200):
    xs = [rng.randint(0, 4) for _ in range(rng.randint(0, 5))]
    if fast_unique_sums(xs) != slow_unique_sums(xs):
        print(f"try {attempt}: {xs} gives {fast_unique_sums(xs)}, the oracle says {slow_unique_sums(xs)}")
        break
