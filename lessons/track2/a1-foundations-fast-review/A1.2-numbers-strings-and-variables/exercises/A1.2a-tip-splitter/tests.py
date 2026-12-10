"""Hidden tests for exercise A1.2a, "Tip splitter".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('100, 20%, 4 people', stdin='100\n20\n4\n')
def test_100_20_4_people():
    assert '30.00' in out, 'For a 100 bill, 20% tip and 4 people, each share should be printed as 30.00'


@case('80, 15%, 3 people', stdin='80\n15\n3\n')
def test_80_15_3_people():
    assert '30.67' in out, 'For an 80 bill, 15% tip and 3 people, each share should be printed as 30.67 (two decimals)'


@case('split_bill returns both numbers', stdin='1\n0\n1\n')
def test_split_bill_returns_both_numbers():
    t, sh = split_bill(50, 10, 2)
    assert abs(t - 55) < 1e-9 and abs(sh - 27.5) < 1e-9, 'split_bill(50, 10, 2) should return (55.0, 27.5)'
