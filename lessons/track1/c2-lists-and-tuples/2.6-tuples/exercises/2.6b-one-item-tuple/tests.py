"""Hidden tests for exercise 2.6b, "One-item tuple".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('int versus tuple')
def test_int_versus_tuple():
    assert "<class 'int'>" in out and "<class 'tuple'>" in out, 'Print the type of (42) and of (42,): one is int, the other tuple'


@case('List to tuple and back')
def test_list_to_tuple_and_back():
    ts = [v for v in ns.values() if isinstance(v, tuple) and len(v) >= 2]
    assert ts, 'Store the converted tuple in a variable'
    assert str(ts[0]) in out and str(list(ts[0])) in out, 'Print the tuple and the list you get back from it'
