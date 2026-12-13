def conflict(state, next_x):
    for y, x in enumerate(state):
        if x == next_x or abs(x - next_x) == y:
            return True
    return False


print(conflict((1, 3, 0), 2))
