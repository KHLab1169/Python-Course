"""Hidden tests for exercise 11.3r, "Refactor: Tidy a file reader".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Names')
def test_names():
    open('n.txt', 'w', encoding='utf-8').write('ada lovelace\n\n  grace hopper \n')
    assert read_names('n.txt') == 'Ada Lovelace, Grace Hopper', read_names('n.txt')


@case('Empty file')
def test_empty_file():
    open('e.txt', 'w', encoding='utf-8').write('')
    assert read_names('e.txt') == ''


@case('Cleaned up', static=True)
def test_cleaned_up():
    from pro_notes import pro_notes
    _left = [n for n in pro_notes(code) if n['rule'] in ['withopen', 'join']]
    assert not _left, 'Still to clean up: ' + '; '.join('line %d: %s' % (n['line'], n['title']) for n in _left)
