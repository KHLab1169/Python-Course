"""Hidden tests for exercise A4.2a, "Vector2D".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('+ and - and ==')
def test_and_and():
    a, b = Vector2D(3, 4), Vector2D(1, -2)
    assert a + b == Vector2D(4, 2), 'Vector2D(3, 4) + Vector2D(1, -2) should equal Vector2D(4, 2)'
    assert a - b == Vector2D(2, 6), 'Subtraction should work component by component'


@case('scalar * on both sides')
def test_scalar_on_both_sides():
    a = Vector2D(3, 4)
    assert a * 2 == Vector2D(6, 8), 'v * 2 should scale both parts'
    assert 2 * a == Vector2D(6, 8), '2 * v should work too (hint: __rmul__)'


@case('abs, repr and truthiness')
def test_abs_repr_and_truthiness():
    a = Vector2D(3, 4)
    assert abs(a) == 5, 'abs(Vector2D(3, 4)) should be 5'
    assert 'Vector2D' in repr(a) and '3' in repr(a) and '4' in repr(a), 'repr should name the class and both values'
    assert not Vector2D(0, 0) and bool(a), 'The zero vector should be falsy and others truthy'
