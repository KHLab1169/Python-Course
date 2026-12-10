"""Hidden tests for exercise 6.6r, "Refactor: Tidy a word counter".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Counts')
def test_counts():
    assert word_report('b a B') == 'a: 1\nb: 2', repr(word_report('b a B'))


@case('Empty')
def test_empty():
    assert word_report('') == ''


@case('Cleaned up', static=True)
def test_cleaned_up():
    from pro_notes import pro_notes
    _left = [n for n in pro_notes(code) if n['rule'] in ['countget', 'fstr', 'aug']]
    assert not _left, 'Still to clean up: ' + '; '.join('line %d: %s' % (n['line'], n['title']) for n in _left)
