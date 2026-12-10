"""Hidden tests for exercise 11.1a, "Diary".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Writes a dated entry', stdin='Learned files\n')
def test_writes_a_dated_entry():
    from datetime import date
    import os
    assert os.path.exists('diary.txt'), 'Write the entry to diary.txt'
    text = open('diary.txt').read()
    assert 'Learned files' in text and str(date.today()) in text, "diary.txt should contain today's date and the entry"
    assert 'Learned files' in out, 'Print the diary after writing'


@case('Appends instead of replacing', stdin='Learned files\n')
def test_appends_instead_of_replacing():
    rerun('Second day\n')
    text = open('diary.txt').read()
    assert 'Learned files' in text and 'Second day' in text, "Open the file in append mode ('a') so earlier entries stay"
