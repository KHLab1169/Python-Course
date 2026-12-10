"""Hidden tests for exercise 11.3x, "Weekly challenge: Totals from a file, report to a file".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Totals')
def test_totals():
    open('in.txt', 'w', encoding='utf-8').write('ana,10\nbo,2.5\nana,5\n')
    assert totals('in.txt') == {'ana': 15.0, 'bo': 2.5}, totals('in.txt')


@case('Skips comments and blanks')
def test_skips_comments_and_blanks():
    open('in2.txt', 'w', encoding='utf-8').write('# name,amount\n\n ana , 1.25 \n')
    assert totals('in2.txt') == {'ana': 1.25}


@case('Report')
def test_report():
    write_report({'bo': 2.5, 'ana': 15.0}, 'out.txt')
    assert open('out.txt', encoding='utf-8').read() == 'ana: 15.00\nbo: 2.50\n', repr(open('out.txt', encoding='utf-8').read())


@case('Empty')
def test_empty():
    open('e.txt', 'w', encoding='utf-8').write('')
    assert totals('e.txt') == {}
    write_report({}, 'e_out.txt')
    assert open('e_out.txt', encoding='utf-8').read() == ''


@case('Uses with')
def test_uses_with():
    assert code.count('with open') >= 2, 'Open both files with a with statement'
