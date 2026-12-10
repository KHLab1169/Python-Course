"""Hidden tests for exercise 6.6a, "Recursive sum".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('total adds up a list')
def test_total_adds_up_a_list():
    assert total([3, 5, 7]) == 15, 'total([3, 5, 7]) should be 15'
    assert total([]) == 0, 'total([]) should be 0'


@case('factorial')
def test_factorial():
    assert factorial(5) == 120, 'factorial(5) should be 120'
    assert factorial(0) == 1, 'factorial(0) should be 1'


@case('Both are recursive')
def test_both_are_recursive():
    assert 'total' in total.__code__.co_names, 'total should call itself (recursion), not use sum() or a loop'
    assert 'factorial' in factorial.__code__.co_names, 'factorial should call itself (recursion)'
