"""Hidden tests for exercise A2.3b, "Group and count".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('One row per city')
def test_one_row_per_city():
    r = summarise([('B', 1), ('A', -2), ('B', 3)])
    assert [row[0] for row in r] == ['A', 'B'], 'Return one row per city, sorted by name'


@case('Counts, min, max, mean, below zero')
def test_counts_min_max_mean_below_zero():
    r = summarise([('Montreal', -3), ('Toronto', 2), ('Montreal', -8), ('Montreal', 1)])
    m = [row for row in r if row[0] == 'Montreal'][0]
    assert tuple(m[:4]) == ('Montreal', 3, -8, 1), 'Montreal should have 3 readings, min -8, max 1'
    assert abs(m[4] - (-10/3)) < 1e-9, 'Montreal mean should be -3.33...'
    assert m[5] == 2, 'Montreal has 2 readings below zero'
