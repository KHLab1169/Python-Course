def speedup(p, s):
    """Whole-program speed-up when a fraction p of the time gets s times faster."""
    if not 0 <= p <= 1 or s <= 0:
        raise ValueError("p must be between 0 and 1, and s positive")
    return 1 / ((1 - p) + p / s)


def worth_it(p, s, goal):
    return speedup(p, s) >= goal


def best_possible(p):
    """The limit as s grows without bound."""
    return float("inf") if p == 1 else 1 / (1 - p)
