"""Hidden tests for exercise 1.4b, "Hypotenuse".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Sides 3 and 4 give 5', stdin='3\n4\n')
def test_sides_3_and_4_give_5():
    import re
    nums = [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', out.replace(',', ''))]
    assert any(abs(n - 5) < 0.01 for n in nums), 'With sides 3 and 4 the longest side is 5'


@case('Sides 5 and 12 give 13', stdin='5\n12\n')
def test_sides_5_and_12_give_13():
    import re
    nums = [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', out.replace(',', ''))]
    assert any(abs(n - 13) < 0.01 for n in nums), 'With sides 5 and 12 the longest side is 13'
