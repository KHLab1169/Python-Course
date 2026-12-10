# --- leap.py ---
def is_leap(year: int) -> bool:
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


# --- test_leap.py ---
# Before: one near-identical test per case.
#
# def test_2024():
#     assert is_leap(2024) is True
# def test_1900():
#     assert is_leap(1900) is False
# ... and so on.
#
# After: one test, one table of cases.
import pytest

from leap import is_leap


@pytest.mark.parametrize(
    ("year", "expected"),
    [
        pytest.param(2024, True, id="divisible-by-4"),
        pytest.param(2023, False, id="not-divisible-by-4"),
        pytest.param(1900, False, id="century-not-leap"),
        pytest.param(2000, True, id="400-year-leap"),
        pytest.param(2100, False, id="next-century-not-leap"),
    ],
)
def test_is_leap(year, expected):
    assert is_leap(year) is expected


# ids= also accepts a function that builds a label from each value.
@pytest.mark.parametrize("year", [4, 400, 1600, 2400], ids=lambda y: f"year-{y}")
def test_always_leap(year):
    assert is_leap(year)