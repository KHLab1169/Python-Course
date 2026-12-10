"""Hidden tests for exercise A3.1b, "Number the lines".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Every line is numbered')
def test_every_line_is_numbered():
    open('poem.txt', 'w').write('Beautiful is better than ugly.\nExplicit is better than implicit.\nSimple is better than complex.\n')
    number_lines('poem.txt', 'out.txt')
    lines = open('out.txt').read().splitlines()
    assert len(lines) == 3, 'The copy should have the same 3 lines'
    for n, (line, orig) in enumerate(zip(lines, ['Beautiful', 'Explicit', 'Simple']), start=1):
        assert line.strip().startswith(str(n)) and orig in line, f'Line {n} should start with {n} and keep its text'


@case('Original file unchanged')
def test_original_file_unchanged():
    open('a.txt', 'w').write('x\ny\n')
    number_lines('a.txt', 'b.txt')
    assert open('a.txt').read() == 'x\ny\n', 'Do not modify the source file'
