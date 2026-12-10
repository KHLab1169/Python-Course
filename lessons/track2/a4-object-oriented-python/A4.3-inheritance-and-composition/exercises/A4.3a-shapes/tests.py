"""Hidden tests for exercise A4.3a, "Shapes".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Circle area and perimeter')
def test_circle_area_and_perimeter():
    import math
    c = Circle(2)
    assert math.isclose(c.area(), math.pi * 4), 'Circle(2).area() should be pi * 4'
    assert math.isclose(c.perimeter(), 4 * math.pi), 'Circle(2).perimeter() should be 4 * pi'


@case('Rectangle area and perimeter')
def test_rectangle_area_and_perimeter():
    r = Rectangle(2, 3)
    assert r.area() == 6 and r.perimeter() == 10, 'Rectangle(2, 3) should have area 6 and perimeter 10'


@case('subclasses call super().__init__')
def test_subclasses_call_super_init():
    assert isinstance(Circle(1), Shape) and isinstance(Rectangle(1, 1), Shape), 'Circle and Rectangle should inherit from Shape'
    assert getattr(Circle(1), 'name', None) and getattr(Rectangle(1, 2), 'name', None), 'Each shape should have a name set through super().__init__'
