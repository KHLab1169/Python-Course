import random


def find_counterexample(prop, gen, runs=200, seed=0):
    rng = random.Random(seed)
    for _ in range(runs):
        if not prop(gen(rng)):
            return True
    return None
