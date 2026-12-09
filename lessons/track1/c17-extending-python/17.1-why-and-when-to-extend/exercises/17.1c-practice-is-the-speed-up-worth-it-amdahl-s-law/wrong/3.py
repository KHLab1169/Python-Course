def speedup(p, s):
    if not 0 <= p <= 1 or s <= 0:
        raise ValueError("bad input")
    return 1 / ((1 - p) + p / s)


def worth_it(p, s, goal):
    return speedup(p, s) > goal


def best_possible(p):
    return float("inf") if p == 1 else 1 / (1 - p)
