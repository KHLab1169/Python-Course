import random


def integers(lo, hi):
    def gen(rng):
        return rng.randint(lo, hi)

    return gen


def lists(element, max_size):
    pass


def one_of(*gens):
    pass
