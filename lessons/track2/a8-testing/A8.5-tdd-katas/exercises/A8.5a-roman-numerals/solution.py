# --- roman.py ---
VALUES = [
    (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
    (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
    (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
]


def to_roman(n: int) -> str:
    if not 1 <= n <= 3999:
        raise ValueError("roman numerals cover 1 to 3999")
    out = []
    for value, symbol in VALUES:
        count, n = divmod(n, value)
        out.append(symbol * count)
    return "".join(out)


def from_roman(s: str) -> int:
    singles = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    total = 0
    for i, ch in enumerate(s):
        if ch not in singles:
            raise ValueError(f"not a roman numeral: {s!r}")
        value = singles[ch]
        # A smaller symbol before a larger one subtracts: IV, IX, XL, ...
        if i + 1 < len(s) and singles.get(s[i + 1], 0) > value:
            total -= value
        else:
            total += value
    if not s or to_roman(total) != s:  # rejects forms like "IIII" or "VX"
        raise ValueError(f"not a canonical roman numeral: {s!r}")
    return total


# --- test_roman.py ---
# Written one test at a time; each new test failed before the code changed.
import pytest

from roman import from_roman, to_roman


@pytest.mark.parametrize(
    ("n", "roman"),
    [(1, "I"), (3, "III"), (4, "IV"), (9, "IX"), (14, "XIV"), (40, "XL"),
     (90, "XC"), (400, "CD"), (1994, "MCMXCIV"), (2026, "MMXXVI"), (3999, "MMMCMXCIX")],
)
def test_both_directions(n, roman):
    assert to_roman(n) == roman
    assert from_roman(roman) == n


@pytest.mark.parametrize("n", [0, -1, 4000])
def test_out_of_range(n):
    with pytest.raises(ValueError):
        to_roman(n)


@pytest.mark.parametrize("bad", ["", "IIII", "VX", "ABC", "IC"])
def test_rejects_invalid(bad):
    with pytest.raises(ValueError):
        from_roman(bad)


def test_round_trip_every_number():
    assert all(from_roman(to_roman(n)) == n for n in range(1, 4000))