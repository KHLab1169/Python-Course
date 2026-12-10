"""Hidden tests for exercise 9.4c, "Practice: A countdown iterator".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Counts down')
def test_counts_down():
    assert list(Countdown(3)) == [3, 2, 1]


@case('next() by hand')
def test_next_by_hand():
    c = Countdown(2)
    assert next(c) == 2 and next(c) == 1
    try:
        next(c)
    except StopIteration:
        pass
    else:
        raise AssertionError('After the last number, next() should raise StopIteration')


@case('Zero')
def test_zero():
    assert list(Countdown(0)) == []


@case('Its own iterator, used once')
def test_its_own_iterator_used_once():
    c = Countdown(3)
    assert iter(c) is c, '__iter__ should return self'
    list(c)
    assert list(c) == [], 'Once used up it stays used up'
