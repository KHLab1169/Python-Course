"""Hidden tests for exercise 5.4a, "Ticket price".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Age 8 pays 7', stdin='8\n')
def test_age_8_pays_7():
    import re
    nums = [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', out.replace(',', ''))]
    assert nums and abs(nums[-1] - 7) < 0.01, 'A child of 8 pays half price: $7'


@case('Age 30 pays 14', stdin='30\n')
def test_age_30_pays_14():
    import re
    nums = [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', out.replace(',', ''))]
    assert nums and abs(nums[-1] - 14) < 0.01, 'An adult of 30 pays the full $14'


@case('Age 65 pays 7', stdin='65\n')
def test_age_65_pays_7():
    import re
    nums = [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', out.replace(',', ''))]
    assert nums and abs(nums[-1] - 7) < 0.01, 'At 65 the senior discount applies: $7'


@case('Age 12 pays 14', stdin='12\n')
def test_age_12_pays_14():
    import re
    nums = [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', out.replace(',', ''))]
    assert nums and abs(nums[-1] - 14) < 0.01, 'At 12 the child discount no longer applies: $14'
