"""Hidden tests for exercise 1.2a, "Division three ways".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Shows 3.4 from /')
def test_shows_3_4_from():
    import re
    nums = [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', out.replace(',', ''))]
    assert any(abs(n - 3.4) < 0.01 for n in nums), '17 / 5 should give 3.4'


@case('Shows 3 from // and 2 from %')
def test_shows_3_from_and_2_from():
    import re
    nums = [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', out.replace(',', ''))]
    assert 3 in nums, '17 // 5 should give 3'
    assert 2 in nums, '17 % 5 should give 2'


@case('Puts 17 back together')
def test_puts_17_back_together():
    import re
    nums = [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', out.replace(',', ''))]
    assert 17 in nums, '(17 // 5) * 5 + 17 % 5 should give back 17'
