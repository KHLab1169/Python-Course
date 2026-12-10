"""Hidden tests for exercise 6.2b, "Safe version".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Returns the list with the item added')
def test_returns_the_list_with_the_item_added():
    r = add_item(['tea', 'sugar'], 'lemon')
    assert r == ['tea', 'sugar', 'lemon'], "add_item(['tea', 'sugar'], 'lemon') should return ['tea', 'sugar', 'lemon']"


@case('Leaves the original alone')
def test_leaves_the_original_alone():
    orig = ['tea', 'sugar']
    r = add_item(orig, 'lemon')
    assert orig == ['tea', 'sugar'], 'The list passed in must not change'
    assert r is not orig, 'Return a new list, not the same list object'
