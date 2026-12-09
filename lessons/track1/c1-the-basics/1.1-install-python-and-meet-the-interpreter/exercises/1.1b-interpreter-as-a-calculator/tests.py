"""Hidden tests for exercise 1.1b, "Interpreter as a calculator".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Minutes in a week')
def test_minutes_in_a_week():
    import re
    nums = [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', out.replace(',', ''))]
    assert any(abs(n - 10080) < 0.01 for n in nums), 'Expected the minutes in a week: 60 * 24 * 7'


@case('Seconds in a year')
def test_seconds_in_a_year():
    import re
    nums = [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', out.replace(',', ''))]
    assert any(abs(n - 31536000) < 0.01 for n in nums), 'Expected the seconds in a 365-day year'
