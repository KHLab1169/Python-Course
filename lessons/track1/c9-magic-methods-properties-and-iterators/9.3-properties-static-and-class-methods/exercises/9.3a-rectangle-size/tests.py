"""Hidden tests for exercise 9.3a, "Rectangle size".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Gets the size')
def test_gets_the_size():
    r = Rectangle(2, 3)
    assert isinstance(vars(Rectangle).get('size'), property), 'Make size a property with @property'
    assert tuple(r.size) == (2, 3), 'Rectangle(2, 3).size should be (2, 3)'


@case('Sets the size')
def test_sets_the_size():
    r = Rectangle(2, 3)
    r.size = (10, 5)
    assert (r.width, r.height) == (10, 5), 'Setting r.size = (10, 5) should set width to 10 and height to 5'
