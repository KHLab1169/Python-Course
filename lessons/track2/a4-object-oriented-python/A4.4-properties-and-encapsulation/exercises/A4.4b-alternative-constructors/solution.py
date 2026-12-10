import re

PATTERN = re.compile(r"(?:(\d+)h)?\s*(?:(\d+)m)?")


class Duration:
    def __init__(self, minutes):
        if minutes < 0:
            raise ValueError("duration cannot be negative")
        self.minutes = minutes

    @classmethod
    def from_string(cls, text):
        """Build a Duration from '3h20m', '45m' or '2h'."""
        m = PATTERN.fullmatch(text.strip().lower())
        if not m or not any(m.groups()):
            raise ValueError(f"cannot read a duration from {text!r}")
        hours, minutes = (int(g) if g else 0 for g in m.groups())
        return cls(hours * 60 + minutes)

    @staticmethod
    def format_minutes(minutes):
        hours, rest = divmod(minutes, 60)
        return f"{hours}h{rest:02d}m" if hours else f"{rest}m"

    def __repr__(self):
        return f"Duration({self.format_minutes(self.minutes)})"

    def __add__(self, other):
        return Duration(self.minutes + other.minutes)


if __name__ == "__main__":
    parts = [Duration.from_string(s) for s in ["3h20m", "45m", "2h", "1h 5m"]]
    print(parts, sum(parts, Duration(0)))
    assert parts[0].minutes == 200 and parts[3].minutes == 65
    assert Duration.format_minutes(65) == "1h05m"
    for bad in ["", "abc", "3x"]:
        try:
            Duration.from_string(bad)
        except ValueError as e:
            print("ValueError:", e)