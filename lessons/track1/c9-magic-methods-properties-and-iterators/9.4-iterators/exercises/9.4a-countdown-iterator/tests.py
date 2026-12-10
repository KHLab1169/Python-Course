"""Hidden tests for exercise 9.4a, "Countdown iterator".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Counts down from 5')
def test_counts_down_from_5():
    assert list(Countdown(5)) == [5, 4, 3, 2, 1], 'list(Countdown(5)) should be [5, 4, 3, 2, 1]'


@case('Countdown(0) is empty')
def test_countdown_0_is_empty():
    assert list(Countdown(0)) == [], 'Countdown(0) should produce nothing'


@case('Works in a for loop')
def test_works_in_a_for_loop():
    seen = []
    for n in Countdown(3):
        seen.append(n)
    assert seen == [3, 2, 1], 'A for loop over Countdown(3) should give 3, 2, 1'
