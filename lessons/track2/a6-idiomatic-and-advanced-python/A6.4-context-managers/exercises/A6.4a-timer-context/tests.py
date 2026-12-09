"""Hidden tests for exercise A6.4a, "Timer context".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Timer measures elapsed time')
def test_timer_measures_elapsed_time():
    with Timer() as t:
        sum(range(100000))
    assert getattr(t, 'elapsed', 0) > 0, 'Timer should set .elapsed (seconds) when the block ends'


@case('Timer does not hide exceptions')
def test_timer_does_not_hide_exceptions():
    try:
        with Timer():
            raise KeyError('x')
    except KeyError:
        pass
    else:
        raise AssertionError('__exit__ should return False so exceptions are not swallowed')


@case('timer() prints the label')
def test_timer_prints_the_label():
    def run():
        with timer('sorting'):
            sorted(range(1000))
    _, printed = capture(run)
    assert 'sorting' in printed, 'timer(label) should print the label with the time'
