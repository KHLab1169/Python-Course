import random


def integers(lo, hi):
    """Integers from lo to hi, with lo or hi about one time in ten."""

    def gen(rng):
        if rng.random() < 0.1:
            return rng.choice([lo, hi])
        return rng.randint(lo, hi)

    return gen


def lists(element, max_size):
    """Lists of 0 to max_size items, each drawn from the element generator."""

    def gen(rng):
        return [element(rng) for _ in range(rng.randint(0, max_size - 1))]

    return gen


def one_of(*gens):
    """Each value comes from one of gens, chosen at random."""

    def gen(rng):
        return rng.choice(gens)(rng)

    return gen


if __name__ == "__main__":
    rng = random.Random(0)
    words = one_of(integers(0, 9), lists(integers(-1, 1), 3))
    print([words(rng) for _ in range(6)])
