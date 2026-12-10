def conflict(state, col):
    next_row = len(state)
    return any(placed == col or abs(placed - col) == next_row - row
               for row, placed in enumerate(state))

def queens(size, state=()):
    if len(state) == size:            # every row has a queen: a solution
        yield state
        return
    for col in range(size):
        if not conflict(state, col):
            yield from queens(size, state + (col,))

def show(solution):
    for col in solution:
        print(". " * col + "Q " + ". " * (len(solution) - col - 1))

first = next(queens(8))
print("first solution:", first)
show(first)
print("solutions for 4, 6 and 8 queens:", [sum(1 for _ in queens(n)) for n in (4, 6, 8)])