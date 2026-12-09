def conflict(state, col):
    return col in state
def queens(n, state=()):
    for col in range(n):
        if not conflict(state, col):
            if len(state) == n - 1:
                yield (col,)
            else:
                for rest in queens(n, state + (col,)):
                    yield (col,) + rest
def count_solutions(n):
    return sum(1 for _ in queens(n))
