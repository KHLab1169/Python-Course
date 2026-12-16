"""Hidden tests for exercise A3.3b, "Meeting planner".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Before both changes')
def test_before_both_changes():
    from datetime import date, time
    got = convert(date(2026, 3, 2), time(9, 0))
    assert got["Europe/Paris"].strftime("%H:%M") == "15:00", f"9:00 in Toronto on 2 March 2026 is 15:00 in Paris, but convert gave {got['Europe/Paris']}"
    assert got["Asia/Tokyo"].strftime("%H:%M") == "23:00", f"9:00 in Toronto on 2 March 2026 is 23:00 in Tokyo, but convert gave {got['Asia/Tokyo']}"


@case('Toronto has changed, Paris has not')
def test_toronto_has_changed_paris_has_not():
    from datetime import date, time
    got = convert(date(2026, 3, 10), time(9, 0))
    assert got["Europe/Paris"].strftime("%H:%M") == "14:00", f"9:00 in Toronto on 10 March 2026 is 14:00 in Paris, but convert gave {got['Europe/Paris']}"
    assert got["Asia/Tokyo"].strftime("%H:%M") == "22:00", f"9:00 in Toronto on 10 March 2026 is 22:00 in Tokyo, but convert gave {got['Asia/Tokyo']}"


@case('After both changes')
def test_after_both_changes():
    from datetime import date, time
    got = convert(date(2026, 3, 30), time(9, 0))
    assert got["Europe/Paris"].strftime("%H:%M") == "15:00", f"9:00 in Toronto on 30 March 2026 is 15:00 in Paris, but convert gave {got['Europe/Paris']}"


@case('The next day in Tokyo')
def test_the_next_day_in_tokyo():
    from datetime import date, time
    got = convert(date(2026, 1, 15), time(20, 30))["Asia/Tokyo"]
    assert (got.day, got.hour, got.minute) == (16, 10, 30), f"20:30 in Toronto on 15 January 2026 is 10:30 on 16 January in Tokyo, but convert gave {got}"


@case('Aware results')
def test_aware_results():
    from datetime import date, datetime, time, timezone
    got = convert(date(2026, 3, 10), time(9, 0))
    assert sorted(got) == ["Asia/Tokyo", "Europe/Paris"], f"the keys should be the two zone names, but they were {sorted(got)}"
    for zone, when in got.items():
        assert when.tzinfo is not None, f"the {zone} time has no time zone: convert the aware Toronto time with astimezone"
        assert when == datetime(2026, 3, 10, 13, 0, tzinfo=timezone.utc), f"the {zone} time should be the same moment as 9:00 in Toronto (13:00 UTC), but it was {when}"
