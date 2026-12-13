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
    for x in range(n):
        if not conflict(state, x):
            yield from queens(n, state + (x,))
            return


print("8 queens:", sum(1 for _ in queens(8)), "solutions")
print(next(queens(8)))
