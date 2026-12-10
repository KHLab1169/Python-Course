"""Hidden tests for exercise 5.3a, "Grade".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('95 is A', stdin='95\n')
def test_95_is_a():
    import re
    assert re.search(r'\bA\b', out.split(':')[-1] if out.count(':') else out), 'A score of 95 should be grade A'


@case('80 is B', stdin='80\n')
def test_80_is_b():
    import re
    assert re.search(r'\bB\b', out.split(':')[-1] if out.count(':') else out), 'A score of 80 should be grade B'


@case('72 is C', stdin='72\n')
def test_72_is_c():
    import re
    assert re.search(r'\bC\b', out.split(':')[-1] if out.count(':') else out), 'A score of 72 should be grade C'


@case('60 is D', stdin='60\n')
def test_60_is_d():
    import re
    assert re.search(r'\bD\b', out.split(':')[-1] if out.count(':') else out), 'A score of 60 should be grade D'


@case('59 is F', stdin='59\n')
def test_59_is_f():
    import re
    assert re.search(r'\bF\b', out.split(':')[-1] if out.count(':') else out), 'A score of 59 should be grade F'
