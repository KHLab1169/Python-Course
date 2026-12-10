"""Hidden tests for exercise A6.2b, "Compose".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('rightmost runs first')
def test_rightmost_runs_first():
    f = compose(lambda x: x + 1, lambda x: x * 10)
    assert f(2) == 21, 'compose(add1, times10)(2) should be add1(times10(2)) = 21'


@case('no functions means identity')
def test_no_functions_means_identity():
    assert compose()(42) == 42, 'compose() with no functions should return its input unchanged'


@case('works with str methods')
def test_works_with_str_methods():
    assert compose(str.strip, str.lower)('  HeLLo ') == 'hello', 'compose(str.strip, str.lower) should lower then strip'
