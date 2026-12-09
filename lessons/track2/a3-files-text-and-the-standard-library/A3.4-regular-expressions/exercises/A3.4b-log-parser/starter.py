import re


def parse(line):
    """Parse '2026-10-31 12:00:01 ERROR db: timeout' into a dict with keys
    date, time, level, source, message. Return None if the line does not match."""
    pass
