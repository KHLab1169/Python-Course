"""Hidden tests for exercise 1.5b, "Commented program".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('100 C is 212 F', stdin='100\n')
def test_100_c_is_212_f():
    import re
    nums = [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', out.replace(',', ''))]
    assert any(abs(n - 212) < 0.01 for n in nums), '100 Celsius should convert to 212 Fahrenheit'


@case('0 C is 32 F', stdin='0\n')
def test_0_c_is_32_f():
    import re
    nums = [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', out.replace(',', ''))]
    assert any(abs(n - 32) < 0.01 for n in nums), '0 Celsius should convert to 32 Fahrenheit'
