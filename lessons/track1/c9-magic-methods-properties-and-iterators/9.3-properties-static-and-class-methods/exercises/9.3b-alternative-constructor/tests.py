"""Hidden tests for exercise 9.3b, "Alternative constructor".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('from_string builds a rectangle')
def test_from_string_builds_a_rectangle():
    assert isinstance(vars(Rectangle).get('from_string'), classmethod), 'from_string should be a @classmethod'
    r = Rectangle.from_string('3x4')
    assert isinstance(r, Rectangle), 'from_string should return a Rectangle'
    assert isinstance(r.width, (int, float)) and isinstance(r.height, (int, float)), "from_string should turn the text into numbers with float() or int(), not keep the strings '3' and '4'"
    assert float(r.width) == 3 and float(r.height) == 4, "from_string('3x4') should give width 3 and height 4"


@case('is_positive is a staticmethod')
def test_is_positive_is_a_staticmethod():
    assert isinstance(vars(Rectangle).get('is_positive'), staticmethod), 'is_positive should be a @staticmethod'
    assert Rectangle.is_positive(5) is True and Rectangle.is_positive(-2) is False, 'is_positive(5) should be True and is_positive(-2) False'
