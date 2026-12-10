"""Hidden tests for exercise 7.4a, "Shapes".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Rectangle area')
def test_rectangle_area():
    assert issubclass(Rectangle, Shape), 'Rectangle should be a subclass of Shape'
    assert Rectangle(3, 4).area() == 12, 'Rectangle(3, 4).area() should be 12'


@case('Circle area')
def test_circle_area():
    import math
    assert issubclass(Circle, Shape), 'Circle should be a subclass of Shape'
    assert abs(Circle(1).area() - math.pi) < 0.01, 'Circle(1).area() should be about 3.14 (pi times radius squared)'
    assert abs(Circle(2).area() - 4 * math.pi) < 0.01, 'Circle(2).area() should be about 12.57'


@case('Shape area is 0 and areas are printed')
def test_shape_area_is_0_and_areas_are_printed():
    assert Shape().area() == 0, 'Shape().area() should return 0'
    assert len([l for l in out.splitlines() if l.strip()]) >= 2, 'Loop over a list of shapes and print each area'
