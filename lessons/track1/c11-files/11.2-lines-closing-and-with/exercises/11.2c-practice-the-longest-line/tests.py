"""Hidden tests for exercise 11.2c, "Practice: The longest line".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Longest line')
def test_longest_line():
    open('a.txt', 'w', encoding='utf-8').write('tea\nbiscuits\njam\n')
    assert longest_line('a.txt') == (2, 'biscuits')


@case('Ties return the first')
def test_ties_return_the_first():
    open('b.txt', 'w', encoding='utf-8').write('abc\nxyz\nab\n')
    assert longest_line('b.txt') == (1, 'abc'), 'For a tie, return the first line'


@case('Empty file')
def test_empty_file():
    open('c.txt', 'w', encoding='utf-8').write('')
    assert longest_line('c.txt') is None


@case('No newline at the end')
def test_no_newline_at_the_end():
    open('d.txt', 'w', encoding='utf-8').write('short\nthe very last line')
    assert longest_line('d.txt') == (2, 'the very last line')


@case('Uses with')
def test_uses_with():
    assert 'with open' in code, 'Open the file with a with statement'
