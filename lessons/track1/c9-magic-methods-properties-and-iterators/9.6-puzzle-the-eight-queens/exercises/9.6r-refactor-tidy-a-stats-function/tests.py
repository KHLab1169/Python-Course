"""Hidden tests for exercise 9.6r, "Refactor: Tidy a stats function".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Stats')
def test_stats():
    assert stats([('ana', 70), ('bo', 95), ('cy', 80)]) == ('bo', 95, 245, 81.7)


@case('Ties keep the first')
def test_ties_keep_the_first():
    assert stats([('a', 5), ('b', 5)]) == ('a', 5, 10, 5.0)


@case('Cleaned up', static=True)
def test_cleaned_up():
    from pro_notes import pro_notes
    _left = [n for n in pro_notes(code) if n['rule'] in ['sumloop', 'unpack']]
    assert not _left, 'Still to clean up: ' + '; '.join('line %d: %s' % (n['line'], n['title']) for n in _left)
