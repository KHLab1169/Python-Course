"""Hidden tests for exercise 10.5a, "Dice roller".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Counts 1000 rolls of two dice')
def test_counts_1000_rolls_of_two_dice():
    ds = [v for v in ns.values() if isinstance(v, dict) and v and all(isinstance(x, int) for x in v.values())]
    ok = [d for d in ds if sum(d.values()) == 1000]
    assert ok, 'Keep the counts in a dictionary (or Counter) whose counts add up to 1000'
    assert all(2 <= k <= 12 for k in ok[0]), 'Totals of two dice are between 2 and 12: add two randint(1, 6) rolls'
    assert len(ok[0]) >= 9, 'With 1000 rolls nearly every total from 2 to 12 should appear'
    # Two dice make 7 six ways and 2 or 12 one way each: about 167 sevens against 56. One
    # randint(2, 12) makes every total equally likely, which isn't two dice.
    assert ok[0].get(7, 0) > ok[0].get(2, 0) + ok[0].get(12, 0), 'Roll two dice and add them: randint(1, 6) + randint(1, 6). Then 7 comes up far more often than 2 or 12, which one randint(2, 12) would not do'


@case('Prints each total')
def test_prints_each_total():
    import re
    nums = [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', out.replace(',', ''))]
    assert all(float(t) in nums for t in range(2, 13)), 'Print the count for every total from 2 to 12'
