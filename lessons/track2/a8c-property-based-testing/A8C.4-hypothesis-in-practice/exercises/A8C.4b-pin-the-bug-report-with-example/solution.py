import re

from hypothesis import example, given, strategies as st


def format_duration(seconds):
    """3725 -> "1h2m5s". Zero is "0s". Negative durations are an error."""
    if seconds < 0:
        raise ValueError("a duration can't be negative")
    hours, rest = divmod(seconds, 3600)
    minutes, secs = divmod(rest, 60)
    parts = [f"{n}{unit}" for n, unit in ((hours, "h"), (minutes, "m"), (secs, "s")) if n]
    return "".join(parts) or "0s"


def parse_duration(text):
    """Turn "1h2m5s" into 3725. Each part is optional, but at least one must be there."""
    match = re.fullmatch(r"(?:(\d+)h)?(?:(\d+)m)?(?:(\d+)s)?", text)
    if not text or not match:
        raise ValueError(f"not a duration: {text!r}")
    hours, minutes, secs = (int(part or 0) for part in match.groups())
    return hours * 3600 + minutes * 60 + secs


@example(31_536_000)  # bug report: a duration of exactly one year didn't survive the round trip
@given(st.integers(min_value=0, max_value=10**9))
def test_round_trip(seconds):
    assert parse_duration(format_duration(seconds)) == seconds
