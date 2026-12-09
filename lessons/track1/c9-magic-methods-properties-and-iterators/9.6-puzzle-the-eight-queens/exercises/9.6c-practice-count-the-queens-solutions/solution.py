def conflict(state, col):
    row = len(state)
    return any(c == col or abs(c - col) == row - r for r, c in enumerate(state))


def queens(n, state=()):
    for col in range(n):
        if not conflict(state, col):
            if len(state) == n - 1:
                yield (col,)
            else:
                for rest in queens(n, state + (col,)):
                    yield (col,) + rest


def count_solutions(n):
    """Return the number of ways to place n non-attacking queens."""
    return sum(1 for _ in queens(n))
