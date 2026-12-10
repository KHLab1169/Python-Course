"""Hidden tests for exercise 6.5c, "Practice: Counters that remember".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Counts 1, 2, 3')
def test_counts_1_2_3():
    c = make_counter()
    assert [c(), c(), c()] == [1, 2, 3], 'A new counter should give 1, 2, 3'


@case('Start and step')
def test_start_and_step():
    d = make_counter(10, 5)
    assert [d(), d()] == [15, 20]


@case('Independent counters')
def test_independent_counters():
    a = make_counter()
    b = make_counter()
    a(); a(); a()
    assert b() == 1, 'Each counter keeps its own count'


@case('Counting down')
def test_counting_down():
    c = make_counter(3, -1)
    assert [c(), c(), c()] == [2, 1, 0]
