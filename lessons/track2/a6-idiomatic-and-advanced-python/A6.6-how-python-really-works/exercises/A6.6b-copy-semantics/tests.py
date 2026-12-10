"""Hidden tests for exercise A6.6b, "Copy semantics".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('changing a board leaves TEMPLATE alone')
def test_changing_a_board_leaves_template_alone():
    b = new_board()
    b[0][0] = 'X'
    assert TEMPLATE[0][0] == '.', 'Changing a new board changed TEMPLATE: the inner rows are shared (shallow copy)'


@case('boards are independent')
def test_boards_are_independent():
    a, b = new_board(), new_board()
    a[1][1] = 'O'
    assert b[1][1] == '.', 'Two new boards should not share rows'
    assert a == [['.', '.', '.'], ['.', 'O', '.'], ['.', '.', '.']], 'A board should be 3x3 dots'
