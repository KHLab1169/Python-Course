"""Hidden tests for exercise A6.3a, "Timer".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('returns the result')
def test_returns_the_result():
    @timed
    def add(a, b):
        'Add two numbers.'
        return a + b
    assert add(2, 3) == 5, 'The decorated function should still return its result'


@case('keeps name and docstring')
def test_keeps_name_and_docstring():
    @timed
    def add(a, b):
        'Add two numbers.'
        return a + b
    assert add.__name__ == 'add' and add.__doc__ == 'Add two numbers.', 'Use functools.wraps so the name and docstring are kept'


@case('logs the duration')
def test_logs_the_duration():
    import logging
    records = []
    class H(logging.Handler):
        def emit(self, record):
            records.append(record.getMessage())
    root = logging.getLogger()
    h = H(); root.addHandler(h); old = root.level; root.setLevel(logging.DEBUG)
    try:
        @timed
        def work():
            return 1
        work()
    finally:
        root.removeHandler(h); root.setLevel(old)
    assert any('work' in r for r in records), 'timed should log a message that names the function'
