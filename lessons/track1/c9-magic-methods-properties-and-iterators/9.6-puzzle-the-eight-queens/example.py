def show(state):
    """Print a board where state[row] is the column of that row's queen."""
    size = len(state)
    for column in state:
        print(". " * column + "Q " + ". " * (size - column - 1))


state = (1, 3, 0, 2)      # a solution for a 4 x 4 board
show(state)

# Two queens attack each other diagonally when the distance between their
# columns equals the distance between their rows.
def attack(row_a, col_a, row_b, col_b):
    return col_a == col_b or abs(col_a - col_b) == abs(row_a - row_b)

print("row 0 col 1 vs row 2 col 3:", attack(0, 1, 2, 3))
print("row 0 col 1 vs row 1 col 3:", attack(0, 1, 1, 3))