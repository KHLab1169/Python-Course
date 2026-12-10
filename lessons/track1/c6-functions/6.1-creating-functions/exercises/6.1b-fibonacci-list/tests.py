"""Hidden tests for exercise 6.1b, "Fibonacci list".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('First 10 numbers')
def test_first_10_numbers():
    r = fibs(10)
    assert r in ([0, 1, 1, 2, 3, 5, 8, 13, 21, 34], [1, 1, 2, 3, 5, 8, 13, 21, 34, 55]), 'fibs(10) should be [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]'


@case('Small values of n')
def test_small_values_of_n():
    assert len(fibs(1)) == 1, 'fibs(1) should return a list with one number'
    assert fibs(0) == [], 'fibs(0) should return an empty list'


@case('Has a docstring')
def test_has_a_docstring():
    assert fibs.__doc__ and fibs.__doc__.strip(), 'Add a docstring: a string in triple quotes on the first line of the function'
