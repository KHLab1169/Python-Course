# Writes a test file, runs pytest on it and prints the report.
# On your computer, save the test file and run: pytest -v
import contextlib, io, re
import pytest
from pathlib import Path

Path("test_passed_in.py").write_text('''
import random
from datetime import date, timedelta
import pytest

def is_overdue(borrowed, today, days=30):
    return today > borrowed + timedelta(days=days)

def deal_hand(rng, size=5):
    deck = [rank + suit for suit in "SHDC" for rank in "A23456789TJQK"]
    return rng.sample(deck, size)

@pytest.mark.parametrize("borrowed, today, expected", [
    (date(2026, 1, 1), date(2026, 1, 31), False),
    (date(2026, 1, 1), date(2026, 2, 1), True),
    (date(2028, 2, 1), date(2028, 3, 2), False),
], ids=["day 30", "day 31", "leap year"])
def test_is_overdue(borrowed, today, expected):
    assert is_overdue(borrowed, today) is expected

def test_hand_is_repeatable():
    assert deal_hand(random.Random(7)) == deal_hand(random.Random(7))

def test_hand_has_no_duplicates():
    hand = deal_hand(random.Random(7), size=52)
    assert len(set(hand)) == 52
''')
ARGS = ["-v", "--no-header", "-p", "no:cacheprovider", "test_passed_in.py"]

out = io.StringIO()
with contextlib.redirect_stdout(out):
    code = pytest.main(ARGS)
print(re.sub(r" in [\d.]+s", "", out.getvalue()).strip())
print("exit code:", code)
