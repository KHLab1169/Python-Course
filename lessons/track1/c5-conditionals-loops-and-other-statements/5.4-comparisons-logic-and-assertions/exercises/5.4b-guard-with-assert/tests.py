"""Hidden tests for exercise 5.4b, "Guard with assert".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('50 is accepted', stdin='50\n')
def test_50_is_accepted():
    assert '50' in out, 'A valid percentage like 50 should be accepted and printed'


@case('150 stops the program', stdin='50\n')
def test_150_stops_the_program():
    try:
        rerun('150\n')
    except AssertionError:
        pass
    else:
        assert False, 'For 150, an assert should stop the program with AssertionError'
