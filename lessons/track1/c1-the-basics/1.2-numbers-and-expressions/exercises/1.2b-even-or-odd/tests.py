"""Hidden tests for exercise 1.2b, "Even or odd".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Remainders for 1234 and 999')
def test_remainders_for_1234_and_999():
    import re
    nums = [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', out.replace(',', ''))]
    assert 0 in nums and 1 in nums, '1234 % 2 should be 0 and 999 % 2 should be 1'


@case('Hex and binary both equal 255')
def test_hex_and_binary_both_equal_255():
    import re
    nums = [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', out.replace(',', ''))]
    assert nums.count(255) >= 2, 'Print both the hexadecimal and the binary literal; each should show 255'
