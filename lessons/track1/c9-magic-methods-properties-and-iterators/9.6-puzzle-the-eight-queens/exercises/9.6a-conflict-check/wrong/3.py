def conflict(state, next_x):
    next_y = len(state)
    for y, x in enumerate(state):
        if x == next_x or next_x - x == next_y - y:
            return True
    return False


print(conflict((1, 3, 0), 2))
