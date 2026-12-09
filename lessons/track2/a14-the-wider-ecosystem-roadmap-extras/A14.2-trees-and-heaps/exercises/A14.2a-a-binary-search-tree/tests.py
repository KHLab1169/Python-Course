"""Hidden tests for exercise A14.2a, "A binary search tree".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('insert, len and in')
def test_insert_len_and_in():
    t = BST()
    assert len(t) == 0 and 3 not in t, 'A new tree is empty'
    assert t.insert(5) is True and t.insert(3) is True and t.insert(8) is True, 'insert returns True for a new value'
    assert len(t) == 3, 'len() counts the values'
    assert 3 in t and 8 in t and 4 not in t, 'in (__contains__) should find 3 and 8 but not 4'


@case('duplicates are ignored')
def test_duplicates_are_ignored():
    t = BST([5, 3])
    assert t.insert(3) is False, 'Inserting a value that is already there returns False'
    assert len(t) == 2, 'A duplicate does not change the size'


@case('it is really a tree')
def test_it_is_really_a_tree():
    t = BST([5, 3, 8, 4])
    r = t.root
    assert r is not None and r.value == 5, 'The first value becomes the root'
    assert r.left is not None and r.left.value == 3 and r.right is not None and r.right.value == 8, 'Smaller values go left, larger go right'
    assert r.left.right is not None and r.left.right.value == 4, '4 is smaller than 5 but larger than 3, so it goes left then right'


@case('iteration is in order')
def test_iteration_is_in_order():
    t = BST([50, 30, 70, 20, 40, 60, 80, 35])
    assert list(t) == [20, 30, 35, 40, 50, 60, 70, 80], 'Iterating gives the values in sorted order (left, node, right)'
    assert list(BST()) == [], 'An empty tree iterates to nothing'


@case('height')
def test_height():
    assert BST().height() == 0, 'An empty tree has height 0'
    assert BST([1]).height() == 1, 'One node has height 1'
    assert BST([5, 3, 8, 1, 4]).height() == 3, 'BST([5, 3, 8, 1, 4]) has height 3'
    assert BST([1, 2, 3, 4, 5]).height() == 5, 'Sorted inserts make a chain: height 5'


@case('min and max')
def test_min_and_max():
    t = BST([5, 3, 8, 1, 9])
    assert t.min() == 1 and t.max() == 9, 'min() and max() follow the left and right edges'
    try:
        BST().min()
    except ValueError:
        pass
    else:
        raise AssertionError('min() of an empty tree raises ValueError')
    try:
        BST().max()
    except ValueError:
        pass
    else:
        raise AssertionError('max() of an empty tree raises ValueError')
