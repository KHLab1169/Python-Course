import random


def find_counterexample(prop, gen, runs=200, seed=0):
    rng = random.Random()
    for _ in range(runs):
        value = gen(rng)
        if not prop(value):
            return value
    return None
