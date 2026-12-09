def conflict(state, next_x):
    next_y = len(state)
    for y, x in enumerate(state):
        if x == next_x or abs(x - next_x) == next_y - y:
            return True
    return False


def queens(n, state=()):
    """Yield every way to place n queens on an n x n board."""
    if len(state) == n:            # every row has a queen: a full solution
        yield state
        return
    for x in range(n):
        if not conflict(state, x):
            yield from queens(n, state + (x,))


def show(state):
    for column in state:
        print(". " * column + "Q " + ". " * (len(state) - column - 1))


print("4 queens:", list(queens(4)))
print("8 queens:", sum(1 for _ in queens(8)), "solutions")
first = next(queens(8))
print(first)
show(first)