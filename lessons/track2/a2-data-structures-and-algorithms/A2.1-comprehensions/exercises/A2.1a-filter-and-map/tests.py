"""Hidden tests for exercise A2.1a, "Filter and map".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Comprehension result')
def test_comprehension_result():
    r = squares_comprehension()
    assert r[:3] == [9, 36, 81] and r[-1] == 9801 and len(r) == 33, 'Expected 33 squares, from 9 to 9801 (99 squared)'


@case('Loop gives the same list')
def test_loop_gives_the_same_list():
    assert squares_loop() == squares_comprehension(), 'Both functions should return the same list'
