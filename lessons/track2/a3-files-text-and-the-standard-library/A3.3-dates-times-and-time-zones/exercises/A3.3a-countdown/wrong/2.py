from datetime import date


def days_until(date_string, today=None):
    """Describe how far away an ISO date (YYYY-MM-DD) is."""
    target = date.fromisoformat(date_string)
    today = today or date.today()
    delta = (today - target).days
    if delta > 1:
        return f"{delta} days to go"
    if delta == 1:
        return "Tomorrow"
    if delta == 0:
        return "Today"
    if delta == -1:
        return "That was yesterday"
    return f"That was {-delta} days ago"


if __name__ == "__main__":
    fixed = date(2026, 10, 31)
    for target in ["2026-12-25", "2026-11-01", "2026-10-31", "2026-10-30", "2026-01-01"]:
        print(target, "->", days_until(target, today=fixed))
    assert days_until("2026-12-25", today=fixed) == "55 days to go"
    assert days_until("2026-01-01", today=fixed) == "That was 303 days ago"
