import copy

TEMPLATE = [["." for _ in range(3)] for _ in range(3)]


def new_board_buggy():
    return TEMPLATE.copy()          # shallow: inner rows are shared


def new_board():
    return copy.deepcopy(TEMPLATE)  # every row is a new list


if __name__ == "__main__":
    game1 = new_board_buggy()
    game1[0][0] = "X"
    print("template after buggy copy:", TEMPLATE[0])
    assert TEMPLATE[0][0] == "X"    # the bug: the template changed

    TEMPLATE[0][0] = "."            # reset
    game2 = new_board()
    game2[0][0] = "O"
    print("template after deepcopy:  ", TEMPLATE[0])
    assert TEMPLATE[0][0] == "."

    # deepcopy is not always needed: a comprehension works for one nested level.
    game3 = [row[:] for row in TEMPLATE]
    game3[1][1] = "X"
    assert TEMPLATE[1][1] == "."
