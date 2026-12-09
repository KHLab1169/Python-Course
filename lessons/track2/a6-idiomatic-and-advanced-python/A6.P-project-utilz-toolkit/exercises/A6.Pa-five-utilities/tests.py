"""Hidden tests for exercise A6.Pa, "Five utilities".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('chunked')
def test_chunked():
    assert list(chunked(range(5), 2)) == [[0, 1], [2, 3], [4]], 'chunked(range(5), 2) should be [[0, 1], [2, 3], [4]]'
    try:
        next(chunked([1], 0))
    except ValueError:
        pass
    else:
        raise AssertionError('chunked with size 0 should raise ValueError')


@case('Timer and working_dir')
def test_timer_and_working_dir():
    import os, tempfile
    with Timer() as t:
        sum(range(50000))
    assert t.elapsed > 0, 'Timer should set .elapsed'
    start = os.getcwd()
    with working_dir(tempfile.mkdtemp()):
        pass
    assert os.getcwd() == start, 'working_dir should restore the folder'


@case('timed and retry decorators')
def test_timed_and_retry_decorators():
    @timed
    def f():
        'doc'
        return 7
    assert f() == 7 and f.__name__ == 'f', 'timed should keep the result and the name'
    calls = []
    @retry(times=3, delay=0, exceptions=(ValueError,))
    def g():
        calls.append(1)
        if len(calls) < 2:
            raise ValueError
        return 'ok'
    assert g() == 'ok' and len(calls) == 2, 'retry should call again after a ValueError'
