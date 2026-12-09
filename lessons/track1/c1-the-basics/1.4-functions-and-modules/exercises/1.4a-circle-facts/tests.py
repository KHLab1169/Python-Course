"""Hidden tests for exercise 1.4a, "Circle facts".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Area is 176.71')
def test_area_is_176_71():
    import re
    nums = [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', out.replace(',', ''))]
    assert any(abs(n - 176.71) < 0.01 for n in nums), 'The area (pi times radius squared) should be 176.71'


@case('Circumference is 47.12')
def test_circumference_is_47_12():
    import re
    nums = [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', out.replace(',', ''))]
    assert any(abs(n - 47.12) < 0.01 for n in nums), 'The circumference (2 times pi times radius) should be 47.12'
