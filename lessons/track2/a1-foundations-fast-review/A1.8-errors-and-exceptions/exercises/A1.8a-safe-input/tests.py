"""Hidden tests for exercise A1.8a, "Safe input".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Valid on first try')
def test_valid_on_first_try():
    v, p = capture(ask_int, 'Age: ', 0, 130, stdin='42\n')
    assert v == 42, 'Typing 42 should return 42'


@case('Skips text and out-of-range numbers')
def test_skips_text_and_out_of_range_numbers():
    v, p = capture(ask_int, 'Age: ', 0, 130, stdin='abc\n200\n-1\n7\n')
    assert v == 7, 'abc, 200 and -1 are invalid, so the function should keep asking and return 7'
