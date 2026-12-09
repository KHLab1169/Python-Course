def conflict(state, next_x):
    next_y = len(state)                       # the row we are about to fill
    for y, x in enumerate(state):
        same_column = x == next_x
        same_diagonal = abs(x - next_x) == next_y - y
        if same_column or same_diagonal:
            return True
    return False


print(conflict((1, 3, 0), 2))   # False: column 2 on row 3 is safe
print(conflict((1, 3, 0), 1))   # True: same column as the first queen
print(conflict((1, 3, 0), 3))   # True: column 3 is still taken by row 1