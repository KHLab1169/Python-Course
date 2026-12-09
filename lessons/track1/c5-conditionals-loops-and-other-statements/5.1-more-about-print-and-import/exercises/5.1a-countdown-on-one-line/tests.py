"""Hidden tests for exercise 5.1a, "Countdown on one line".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case("Numbers separated by ' ... '")
def test_numbers_separated_by():
    assert '5 ... 4 ... 3 ... 2 ... 1' in out, 'Separate the numbers with " ... " using sep'


@case('All on one line')
def test_all_on_one_line():
    assert any('1' in l and 'Liftoff!' in l for l in out.splitlines()), 'Liftoff! should be on the same line as the numbers (use end)'
