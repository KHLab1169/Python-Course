"""Hidden tests for exercise 5.5a, "Keep asking".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Right on the third try', stdin='abc\nxyz\nopen sesame\n')
def test_right_on_the_third_try():
    import re
    nums = [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', out.replace(',', ''))]
    assert nums and abs(nums[-1] - 3) < 0.01, 'Two wrong guesses then the right one is 3 attempts'


@case('Right first time', stdin='open sesame\n')
def test_right_first_time():
    import re
    nums = [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', out.replace(',', ''))]
    assert nums and abs(nums[-1] - 1) < 0.01, 'Typing the password straight away is 1 attempt'
