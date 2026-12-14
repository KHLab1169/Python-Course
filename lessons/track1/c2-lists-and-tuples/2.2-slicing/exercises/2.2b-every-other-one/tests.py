"""Hidden tests for exercise 2.2b, "Every other one".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Even numbers')
def test_even_numbers():
    assert '[2, 4, 6, 8, 10]' in out, 'Print the even numbers [2, 4, 6, 8, 10]'
    line = next(l for l in out.splitlines() if '[2, 4, 6, 8, 10]' in l)
    label = line[: line.index('[2, 4, 6, 8, 10]')].rsplit(']', 1)[-1].lower()  # the words just before the list
    assert not ('odd' in label and 'even' not in label), 'The even numbers are printed with an Odd label: swap the labels'


@case('Odd numbers')
def test_odd_numbers():
    assert '[1, 3, 5, 7, 9]' in out, 'Print the odd numbers [1, 3, 5, 7, 9]'
    line = next(l for l in out.splitlines() if '[1, 3, 5, 7, 9]' in l)
    label = line[: line.index('[1, 3, 5, 7, 9]')].rsplit(']', 1)[-1].lower()  # the words just before the list
    assert not ('even' in label and 'odd' not in label), 'The odd numbers are printed with an Even label: swap the labels'


@case('Reversed')
def test_reversed():
    assert '[10, 9, 8, 7, 6, 5, 4, 3, 2, 1]' in out, 'Print the whole list reversed, from 10 down to 1'
