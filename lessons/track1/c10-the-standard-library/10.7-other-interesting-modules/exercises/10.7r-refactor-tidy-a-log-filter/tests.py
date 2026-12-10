"""Hidden tests for exercise 10.7r, "Refactor: Tidy a log filter".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Filters')
def test_filters():
    lines = ['INFO up', 'ERROR disk full', 'FATAL boom (ignored)', 'CRITICAL heat', 'WARN slow']
    assert alerts(lines) == ['ERROR disk full', 'CRITICAL heat'], alerts(lines)


@case('Nothing to report')
def test_nothing_to_report():
    assert alerts(['INFO a']) == [] and alerts([]) == []


@case('Cleaned up', static=True)
def test_cleaned_up():
    from pro_notes import pro_notes
    _left = [n for n in pro_notes(code) if n['rule'] in ['inchain', 'nestedif']]
    assert not _left, 'Still to clean up: ' + '; '.join('line %d: %s' % (n['line'], n['title']) for n in _left)
