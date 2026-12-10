"""Hidden tests for exercise 12.1c, "Practice: The logic behind a calculator's buttons".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Digits')
def test_digits():
    assert press("0", "7") == "7", "a lone 0 is replaced"
    assert press("12", "3") == "123"
    assert press("0.", "5") == "0.5", "only a display of exactly 0 is replaced"


@case('One decimal point')
def test_one_decimal_point():
    assert press("1", ".") == "1."
    assert press("1.5", ".") == "1.5"
    assert press("0", ".") == "0."


@case('Clear and backspace')
def test_clear_and_backspace():
    assert press("123", "C") == "0"
    assert press("123", "<") == "12"
    assert press("8", "<") == "0"
    assert press("0", "<") == "0"


@case('Other keys')
def test_other_keys():
    assert press("42", "x") == "42"
    assert press("42", "") == "42"
    assert press("42", "12") == "42"
