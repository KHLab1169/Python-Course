def conflict(state, next_x):
    next_y = len(state)
    for y, x in enumerate(state):
        if x == next_x or abs(x - next_x) == next_y - y:
            return True
    return False


def queens(n, state=()):
    if len(state) == n:
        yield state
        return
    for x in range(n - 1):
        if not conflict(state, x):
            yield from queens(n, state + (x,))


print("8 queens:", sum(1 for _ in queens(8)), "solutions")
for column in next(queens(8)):
    print(". " * column + "Q")
