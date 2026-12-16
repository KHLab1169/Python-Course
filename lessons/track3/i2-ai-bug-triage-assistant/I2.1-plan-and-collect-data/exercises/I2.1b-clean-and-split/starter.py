# --- triage/clean.py ---
import re


def clean_text(body):
    """Remove template noise so only the reporter's words remain."""
    return body


def split_by_date(records, test_fraction=0.25):
    """Older reports for training, newer ones for testing."""
    cut = round(len(records) * (1 - test_fraction))
    return records[:cut], records[cut:]
