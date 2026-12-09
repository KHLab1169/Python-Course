"""Hidden tests for exercise 8.2b, "Keep trying".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Accepts a whole number after a bad one', stdin='abc\n7\n')
def test_accepts_a_whole_number_after_a_bad_one():
    assert out.strip(), 'Print something once a whole number is entered'


@case('Keeps asking after 4.5', stdin='7\n')
def test_keeps_asking_after_4_5():
    kept = False
    try:
        rerun('abc\n4.5\n')
    except EOFError:
        kept = True
    assert kept, '4.5 is not a whole number: the program should ask again (use int(), not float())'
