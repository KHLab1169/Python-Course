"""Hidden tests for exercise A3.1a, "Line counter".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Counts a sample file', setup="open('sample.txt', 'w', encoding='utf-8').write('hello world\\nthe quick brown fox\\n\\nend\\n')")
def test_counts_a_sample_file():
    assert tuple(wc('sample.txt')) == (4, 7, 37), 'For the sample file expect (4 lines, 7 words, 37 characters, newlines included)'


@case('Works with a Path')
def test_works_with_a_path():
    from pathlib import Path
    open('one.txt', 'w').write('just one line')
    assert tuple(wc(Path('one.txt'))) == (1, 3, 13), 'A single line without a newline: (1, 3, 13)'
