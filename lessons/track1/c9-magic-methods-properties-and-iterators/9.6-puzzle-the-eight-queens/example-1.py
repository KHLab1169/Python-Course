def conflict(state, col):
    """Would a queen in the next row at column `col` be attacked?"""
    next_row = len(state)
    for row, placed in enumerate(state):
        if placed == col or abs(placed - col) == next_row - row:
            return True
    return False

state = (1, 3)              # row 0: column 1, row 1: column 3
for col in range(4):
    print(f"row 2, column {col}:", "attacked" if conflict(state, col) else "safe")