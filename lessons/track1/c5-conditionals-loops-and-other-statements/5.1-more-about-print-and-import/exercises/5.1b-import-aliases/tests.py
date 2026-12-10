"""Hidden tests for exercise 5.1b, "Import aliases".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('math imported under a short name')
def test_math_imported_under_a_short_name():
    import math
    assert any(v is math for k, v in ns.items() if k != 'math'), 'Import math with an alias, like import math as m'


@case('sqrt and pi imported directly')
def test_sqrt_and_pi_imported_directly():
    assert 'sqrt' in ns and 'pi' in ns, 'Use from math import sqrt, pi'


@case('Results printed')
def test_results_printed():
    assert '4.0' in out and '9.0' in out, 'Print some results, for example sqrt(16) and sqrt(81)'
