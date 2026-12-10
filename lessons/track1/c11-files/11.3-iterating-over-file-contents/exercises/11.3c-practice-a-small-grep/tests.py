"""Hidden tests for exercise 11.3c, "Practice: A small grep".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Matches')
def test_matches():
    open('log.txt', 'w', encoding='utf-8').write('ERROR disk full\nok\nerror: timeout\n')
    assert grep('log.txt', 'error') == ['1: ERROR disk full', '3: error: timeout']


@case('Case-insensitive word')
def test_case_insensitive_word():
    open('log.txt', 'w', encoding='utf-8').write('Tea time\n')
    assert grep('log.txt', 'TEA') == ['1: Tea time']


@case('No matches')
def test_no_matches():
    open('log.txt', 'w', encoding='utf-8').write('a\nb\n')
    assert grep('log.txt', 'zzz') == []


@case('Missing file is an error')
def test_missing_file_is_an_error():
    try:
        grep('missing.txt', 'x')
    except FileNotFoundError:
        pass
    else:
        raise AssertionError('A missing file should raise FileNotFoundError')
