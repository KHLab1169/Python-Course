"""Hidden tests for exercise 7.4c, "Practice: Shapes with inheritance".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Rectangle')
def test_rectangle():
    assert Rectangle(3, 4).describe() == 'Rectangle with area 12'


@case('Square')
def test_square():
    assert Square(2.5).describe() == 'Square with area 6.25', 'The name comes from the class: Square'


@case('Inheritance')
def test_inheritance():
    s = Square(1)
    assert isinstance(s, Rectangle) and isinstance(s, Shape), 'A Square is a Rectangle, which is a Shape'
    assert s.width == 1 and s.height == 1


@case('Uses super()')
def test_uses_super():
    import re
    assert re.search(r'super\(\)\.__init__', code), 'Square should call super().__init__(side, side)'
