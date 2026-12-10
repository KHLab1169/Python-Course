"""Hidden tests for exercise 7.2c, "Practice: A tally counter class".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Counts up')
def test_counts_up():
    t = Tally()
    t.add()
    assert t.add(3) == 4 and t.value == 4, 'After add() and add(3) the value should be 4'


@case('Starting value')
def test_starting_value():
    assert Tally(5).add(2) == 7


@case('Reset')
def test_reset():
    t = Tally(9)
    t.reset()
    assert t.value == 0


@case('Negative is refused')
def test_negative_is_refused():
    t = Tally(2)
    assert t.add(-1) == 2 and t.value == 2, 'add(-1) should leave the value unchanged and return it'


@case('Independent objects')
def test_independent_objects():
    a, b = Tally(), Tally()
    a.add(5)
    assert b.value == 0, 'Each Tally has its own value'
