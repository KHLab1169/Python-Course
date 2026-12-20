def shrink_list(xs, fails):
    """Given a list of ints that fails, return a simpler list that still fails and can't be simplified
    by one more step: removing an element, setting it to 0, or moving it one step closer to zero."""
    current = list(xs)
    changed = True
    while changed:
        changed = False
        for candidate in simpler(current):
            if fails(candidate):
                current, changed = candidate, True
                break
    return current


def simpler(xs):
    """Every one-step simplification of xs, the biggest steps first."""
    for i in range(len(xs)):
        yield xs[:i] + xs[i + 1 :]
    for i, x in enumerate(xs):
        for smaller in (0, x // 2 if x > 0 else -(-x // 2), x - 1 if x > 0 else x + 1):
            if abs(smaller) < abs(x):
                yield xs[:i] + [smaller] + xs[i + 1 :]


if __name__ == "__main__":
    print(shrink_list([5, 30, 2, 41, 7], lambda xs: sum(xs) > 50))
