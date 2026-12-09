"""Hidden tests for exercise 6.5a, "Counter closure".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Counts 1, 2, 3')
def test_counts_1_2_3():
    c = make_counter()
    assert callable(c), 'make_counter() should return a function'
    assert [c(), c(), c()] == [1, 2, 3], 'Calling the counter three times should give 1, 2, 3'


@case('Each counter is independent')
def test_each_counter_is_independent():
    a = make_counter()
    a()
    a()
    b = make_counter()
    assert b() == 1, 'A new counter should start again at 1'
    assert a() == 3, 'The first counter should carry on from where it was'
