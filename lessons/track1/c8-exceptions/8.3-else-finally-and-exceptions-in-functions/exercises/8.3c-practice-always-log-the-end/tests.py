"""Hidden tests for exercise 8.3c, "Practice: Always log the end".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Success')
def test_success():
    log = []
    assert process([1, 2, 3], log) == 6
    assert log == ['start', 'total 6', 'end'], f'log should be ["start", "total 6", "end"], got {log}'


@case('Error reaches the caller')
def test_error_reaches_the_caller():
    log = []
    try:
        process([1, 'x'], log)
    except TypeError:
        pass
    else:
        raise AssertionError('A non-number should raise TypeError to the caller')
    assert log == ['start', 'end'], f'After an error log should be ["start", "end"], got {log}'


@case('Empty list')
def test_empty_list():
    log = []
    assert process([], log) == 0 and log == ['start', 'total 0', 'end']
