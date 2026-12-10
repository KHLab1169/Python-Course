"""Hidden tests for exercise A6.3b, "Retry".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('retries until success')
def test_retries_until_success():
    calls = []
    @retry(times=3, delay=0, exceptions=(IOError,))
    def flaky():
        calls.append(1)
        if len(calls) < 3:
            raise IOError('busy')
        return 'data'
    r, _ = capture(flaky)
    assert r == 'data' and len(calls) == 3, f'Should succeed on the third attempt, made {len(calls)} calls'


@case('gives up after the last attempt')
def test_gives_up_after_the_last_attempt():
    calls = []
    @retry(times=2, delay=0, exceptions=(IOError,))
    def always():
        calls.append(1)
        raise IOError('down')
    try:
        capture(always)
    except IOError:
        pass
    else:
        raise AssertionError('After the last attempt the IOError should be raised again')
    assert len(calls) == 2, f'times=2 should make exactly 2 attempts, made {len(calls)}'


@case('other exceptions are not retried')
def test_other_exceptions_are_not_retried():
    calls = []
    @retry(times=3, delay=0, exceptions=(IOError,))
    def bad():
        calls.append(1)
        raise ValueError('no')
    try:
        capture(bad)
    except ValueError:
        pass
    else:
        raise AssertionError('A ValueError should pass straight through')
    assert len(calls) == 1, 'Exceptions not in the list should not be retried'
