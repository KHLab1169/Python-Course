"""Hidden tests for exercise P4.3a, "Sources and destinations".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Defines HTMLDestination, NewsAgent, PlainDestination, RSSSource', static=True)
def test_defines_htmldestination_newsagent_plaindestinati():
    import re
    missing = [n for n in ['HTMLDestination', 'NewsAgent', 'PlainDestination', 'RSSSource'] if not re.search(r'^\s*(?:async\s+)?(?:def|class)\s+' + n + r'\b', code, re.M)]
    assert not missing, 'Define ' + ', '.join(missing) + ' (the task names ' + ('it' if len(missing) == 1 else 'them') + ')'
