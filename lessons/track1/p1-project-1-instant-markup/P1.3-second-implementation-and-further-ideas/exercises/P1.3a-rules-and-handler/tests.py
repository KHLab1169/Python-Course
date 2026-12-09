"""Hidden tests for exercise P1.3a, "Rules and handler".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Defines Handler, Rule', static=True)
def test_defines_handler_rule():
    import re
    missing = [n for n in ['Handler', 'Rule'] if not re.search(r'^\s*(?:async\s+)?(?:def|class)\s+' + n + r'\b', code, re.M)]
    assert not missing, 'Define ' + ', '.join(missing) + ' (the task names ' + ('it' if len(missing) == 1 else 'them') + ')'


@case('Runs without errors')
def test_runs_without_errors():
    pass


@case('Prints its results')
def test_prints_its_results():
    assert out.strip(), 'The program ran but printed nothing: print the results so you can see them'
