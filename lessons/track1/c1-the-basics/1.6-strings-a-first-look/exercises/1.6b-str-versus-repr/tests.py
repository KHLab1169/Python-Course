"""Hidden tests for exercise 1.6b, "str versus repr".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('print() shows two lines')
def test_print_shows_two_lines():
    assert 'Hello,\nworld!' in out, 'print() should show Hello, and world! on two lines'


@case('repr() shows the \\n')
def test_repr_shows_the_n():
    assert "'Hello,\\nworld!'" in out, 'repr() should show the text with the \\n visible'


@case('Raw string path')
def test_raw_string_path():
    assert 'C:\\new\\table' in out, 'The path should print as C:\\new\\table (use a raw string)'
