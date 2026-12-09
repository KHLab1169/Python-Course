"""Hidden tests for exercise A2.5b, "Linked list".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('append and to_list')
def test_append_and_to_list():
    ll = LinkedList()
    for v in [1, 2, 3]:
        ll.append(v)
    assert ll.to_list() == [1, 2, 3], 'After appending 1, 2, 3, to_list() should be [1, 2, 3]'


@case('find')
def test_find():
    ll = LinkedList()
    for v in 'abc':
        ll.append(v)
    assert ll.find('c') == 2 and ll.find('z') == -1, 'find should return the index, or -1 when missing'


@case('remove head, middle and tail')
def test_remove_head_middle_and_tail():
    ll = LinkedList()
    for v in [1, 2, 3, 4]:
        ll.append(v)
    assert ll.remove(1) and ll.remove(3) and ll.remove(4), 'remove should return True for values that exist'
    assert ll.to_list() == [2], 'After removing 1, 3 and 4 only [2] should remain'
    assert ll.remove(99) is False, 'Removing a missing value should return False'
    ll.append(5)
    assert ll.to_list() == [2, 5], 'append should still work after removing the tail'


@case('reverse')
def test_reverse():
    ll = LinkedList()
    for v in [1, 2, 3]:
        ll.append(v)
    ll.reverse()
    assert ll.to_list() == [3, 2, 1], 'reverse should reverse the list in place'
    ll.append(0)
    assert ll.to_list() == [3, 2, 1, 0], 'append after reverse should add to the new end'
