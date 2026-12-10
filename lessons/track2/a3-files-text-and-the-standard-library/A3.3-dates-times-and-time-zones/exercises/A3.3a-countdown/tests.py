"""Hidden tests for exercise A3.3a, "Countdown".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Future date')
def test_future_date():
    from datetime import date
    r = days_until('2026-12-25', today=date(2026, 10, 31))
    assert isinstance(r, str) and '55' in r, 'Christmas 2026 is 55 days after Oct 31, 2026'


@case('Past date gets its own message')
def test_past_date_gets_its_own_message():
    from datetime import date
    r = days_until('2026-01-01', today=date(2026, 10, 31))
    assert '303' in r and '-303' not in r, 'Jan 1 was 303 days before Oct 31: show 303, not -303'
    assert any(w in r.lower() for w in ['ago', 'past', 'was', 'passed', 'since']), 'Use a friendly message for past dates, such as 303 days ago'


@case('Today')
def test_today():
    from datetime import date
    r = days_until('2026-10-31', today=date(2026, 10, 31))
    assert isinstance(r, str) and r != days_until('2026-11-05', today=date(2026, 10, 31)), 'The same day should get its own message'
