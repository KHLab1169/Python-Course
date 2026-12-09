"""Hidden tests for exercise A13.4a, "A testable wait_until".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Returns at once when the condition is already true')
def test_returns_at_once_when_the_condition_is_already_tr():

    class FakeTime:
        def __init__(self):
            self.now = 0.0
            self.sleeps = []
        def clock(self):
            return self.now
        def sleep(self, s):
            self.sleeps.append(s)
            self.now += s
    t = FakeTime()
    assert wait_until(lambda: 'ready', clock=t.clock, sleep=t.sleep) == 'ready', 'Return the value the condition gave'
    assert t.sleeps == [], 'No sleeping when the first check succeeds'


@case('Polls until the condition becomes true and returns its value')
def test_polls_until_the_condition_becomes_true_and_retur():

    class FakeTime:
        def __init__(self):
            self.now = 0.0
            self.sleeps = []
        def clock(self):
            return self.now
        def sleep(self, s):
            self.sleeps.append(s)
            self.now += s
    t = FakeTime()
    r = wait_until(lambda: t.now >= 1.2 and {'rows': 3}, timeout=5, interval=0.5, clock=t.clock, sleep=t.sleep)
    assert r == {'rows': 3}, 'Return the truthy value itself, not True'
    assert t.sleeps == [0.5, 0.5, 0.5], 'Checks at 0, 0.5, 1.0 and 1.5 s: three sleeps of 0.5'


@case('Times out with a clear message')
def test_times_out_with_a_clear_message():

    class FakeTime:
        def __init__(self):
            self.now = 0.0
            self.sleeps = []
        def clock(self):
            return self.now
        def sleep(self, s):
            self.sleeps.append(s)
            self.now += s
    t = FakeTime()
    calls = []
    try:
        wait_until(lambda: calls.append(1), timeout=2, interval=0.5, clock=t.clock, sleep=t.sleep)
    except TimeoutError as e:
        assert 'after 2 s' in str(e), 'The message should say how long it waited, e.g. condition not met after 2 s'
    else:
        raise AssertionError('wait_until should raise TimeoutError when the condition never becomes true')
    assert len(calls) == 5, f'Check at 0, 0.5, 1, 1.5 and 2 s: 5 attempts (got {len(calls)})'


@case('Uses the injected clock and sleep, never the real ones')
def test_uses_the_injected_clock_and_sleep_never_the_real():

    class FakeTime:
        def __init__(self):
            self.now = 0.0
            self.sleeps = []
        def clock(self):
            return self.now
        def sleep(self, s):
            self.sleeps.append(s)
            self.now += s
    import time
    real = time.sleep
    time.sleep = lambda s: (_ for _ in ()).throw(AssertionError('Call the sleep you were given, not time.sleep'))
    try:
        t = FakeTime()
        wait_until(lambda: t.now >= 1, timeout=3, interval=0.25, clock=t.clock, sleep=t.sleep)
        assert t.sleeps == [0.25] * 4, 'Four sleeps of 0.25 s before the check at 1.0 s succeeds'
    finally:
        time.sleep = real


@case('Errors raised by the condition are not hidden')
def test_errors_raised_by_the_condition_are_not_hidden():

    class FakeTime:
        def __init__(self):
            self.now = 0.0
            self.sleeps = []
        def clock(self):
            return self.now
        def sleep(self, s):
            self.sleeps.append(s)
            self.now += s
    t = FakeTime()
    def broken():
        raise KeyError('missing field')
    try:
        wait_until(broken, timeout=2, clock=t.clock, sleep=t.sleep)
    except KeyError:
        pass
    else:
        raise AssertionError('Let exceptions from the condition propagate: hiding them turns a bug into a timeout')
