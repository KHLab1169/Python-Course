import random


def find_counterexample(prop, gen, runs=200, seed=0):
    """Draw up to `runs` inputs with gen(rng) from random.Random(seed); return the first input for
    which prop(input) is False, or None if every one passed."""
    rng = random.Random(seed)
    for _ in range(runs):
        value = gen(rng)
        if not prop(value):
            return value
    return None


def reversed_twice_is_original(xs):
    return list(reversed(list(reversed(xs)))) == xs


def small_lists(rng):
    return [rng.randint(-3, 3) for _ in range(rng.randint(0, 6))]


if __name__ == "__main__":
    print(find_counterexample(reversed_twice_is_original, small_lists))
    print(find_counterexample(lambda xs: sum(xs) < 8, small_lists))
