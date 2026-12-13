"""Hidden tests for exercise 6.1a, "Greeting function".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Returns a greeting with the name')
def test_returns_a_greeting_with_the_name():
    r = greet('Noor')
    assert isinstance(r, str), 'greet should return a string (use return, not print)'
    assert 'Noor' in r, 'The greeting should include the name it was given'


@case('Does not print inside the function')
def test_does_not_print_inside_the_function():
    r, p = capture(greet, 'Ana')
    assert p == '', 'greet should return the text; do the printing outside the function'


@case('Prints three greetings')
def test_prints_three_greetings():
    assert len([l for l in out.splitlines() if l.strip()]) >= 3, 'Call greet for three names and print each result'
