"""Hidden tests for exercise A10B.3a, "Write the page object".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Defines GuestbookPage, guestbook_page', static=True)
def test_defines_guestbookpage_guestbook_page():
    import re
    missing = [n for n in ['GuestbookPage', 'guestbook_page'] if not re.search(r'^\s*(?:async\s+)?(?:def|class)\s+' + n + r'\b', code, re.M)]
    assert not missing, 'Define ' + ', '.join(missing) + ' (the task names ' + ('it' if len(missing) == 1 else 'them') + ')'
