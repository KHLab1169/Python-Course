import random


def find_counterexample(prop, gen, runs=200, seed=0):
    for _ in range(runs):
        value = gen(random.Random(seed))
        if not prop(value):
            return value
    return None
