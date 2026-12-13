def conflict(state, next_x):
    for x in state:
        if x == next_x:
            return True
    return False


print(conflict((1, 3, 0), 2))
