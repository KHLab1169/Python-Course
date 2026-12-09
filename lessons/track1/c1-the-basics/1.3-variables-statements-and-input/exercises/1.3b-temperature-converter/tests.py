"""Hidden tests for exercise 1.3b, "Temperature converter".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('21.5 C is 70.7 F', stdin='21.5\n')
def test_21_5_c_is_70_7_f():
    import re
    nums = [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', out.replace(',', ''))]
    assert any(abs(n - 70.7) < 0.01 for n in nums), '21.5 degrees Celsius should convert to 70.7 Fahrenheit'


@case('100 C is 212 F', stdin='100\n')
def test_100_c_is_212_f():
    import re
    nums = [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', out.replace(',', ''))]
    assert any(abs(n - 212) < 0.01 for n in nums), '100 degrees Celsius should convert to 212 Fahrenheit'
