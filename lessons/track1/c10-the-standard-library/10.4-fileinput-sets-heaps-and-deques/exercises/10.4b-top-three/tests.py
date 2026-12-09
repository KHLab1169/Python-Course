"""Hidden tests for exercise 10.4b, "Top three".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Three smallest and largest')
def test_three_smallest_and_largest():
    nums = ns.get('numbers', [42, 7, 19, 3, 88, 25, 61, 11])
    import heapq
    assert str(heapq.nsmallest(3, nums)) in out, 'Print the three smallest: ' + str(heapq.nsmallest(3, nums))
    assert str(heapq.nlargest(3, nums)) in out, 'Print the three largest: ' + str(heapq.nlargest(3, nums))


@case('Deque keeps the last five')
def test_deque_keeps_the_last_five():
    from collections import deque
    ds = [v for v in ns.values() if isinstance(v, deque)]
    assert ds, 'Use a collections.deque'
    assert any(d.maxlen == 5 and len(d) == 5 for d in ds), 'Create the deque with maxlen=5 and add more than five items'
