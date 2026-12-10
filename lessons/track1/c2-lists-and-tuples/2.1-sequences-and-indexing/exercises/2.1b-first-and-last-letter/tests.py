"""Hidden tests for exercise 2.1b, "First and last letter".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('python gives p and n', stdin='python\n')
def test_python_gives_p_and_n():
    import re
    assert re.search(r'\bp\b', out) and re.search(r'\bn\b', out), 'For python, print p and n'


@case('Montreal gives M and l', stdin='Montreal\n')
def test_montreal_gives_m_and_l():
    import re
    assert re.search(r'\bM\b', out) and re.search(r'\bl\b', out), 'For Montreal, print M and l'
