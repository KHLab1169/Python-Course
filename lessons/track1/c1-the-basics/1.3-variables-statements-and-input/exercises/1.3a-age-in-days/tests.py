"""Hidden tests for exercise 1.3a, "Age in days".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Age 30 gives 10950', stdin='30\n')
def test_age_30_gives_10950():
    assert '10950' in out, 'For age 30 the output should include 10950'


@case('Age 1 gives 365', stdin='1\n')
def test_age_1_gives_365():
    assert '365' in out, 'For age 1 the output should include 365'
