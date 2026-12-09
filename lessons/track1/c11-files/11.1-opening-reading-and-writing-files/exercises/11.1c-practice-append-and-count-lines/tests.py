"""Hidden tests for exercise 11.1c, "Practice: Append and count lines".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Appends')
def test_appends():
    append_line('log.txt', 'one')
    append_line('log.txt', 'two')
    assert open('log.txt', encoding='utf-8').read() == 'one\ntwo\n'
    assert count_lines('log.txt') == 2


@case('Missing file')
def test_missing_file():
    assert count_lines('missing.txt') == 0


@case('Keeps earlier lines')
def test_keeps_earlier_lines():
    open('notes.txt', 'w', encoding='utf-8').write('keep me\n')
    append_line('notes.txt', 'added ✔')
    assert open('notes.txt', encoding='utf-8').read() == 'keep me\nadded ✔\n', 'Open with mode "a" so earlier lines stay'
