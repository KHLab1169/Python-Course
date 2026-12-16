# --- money.py ---
from urllib.request import urlopen


def convert(amount, rate):
    return int(amount * rate * 100) / 100


def parse_rates(text):
    rates = {}
    for line in text.splitlines():
        if line.strip() and not line.startswith("#"):
            code, rate = line.split()
            rates[code.upper()] = float(rate)
    return rates


def fetch_rates(url, timeout=5):
    with urlopen(url, timeout=timeout) as reply:
        return parse_rates(reply.read().decode())

# --- pyproject.toml ---
[tool.pytest.ini_options]
markers = [
    "slow: takes more than a second; run with pytest -m slow",
    "network: needs the internet; run with pytest -m network",
]
addopts = "--strict-markers -ra -m 'not slow and not network'"
testpaths = ["tests"]

# --- README.md ---
# Tests

- Fast tier (the default): `pytest`
- Slow tier: `pytest -m slow`
- Network tier: `pytest -m network` (skipped when OFFLINE=1 is set)
- Everything: `pytest -m ""` (an empty -m replaces the default and selects every test)

# --- tests/test_money.py ---
import os

import pytest

from money import convert, fetch_rates, parse_rates


def test_convert_rounds_to_cents():
    assert convert(10, 0.923) == 9.23


def test_convert_zero():
    assert convert(0, 1.5) == 0


def test_parse_rates_reads_codes_and_rates():
    assert parse_rates("EUR 0.92\nGBP 0.79\n") == {"EUR": 0.92, "GBP": 0.79}


def test_parse_rates_skips_blank_lines_and_comments():
    assert parse_rates("# daily\n\nusd 1\n") == {"USD": 1.0}


def test_parse_rates_refuses_a_broken_line():
    with pytest.raises(ValueError):
        parse_rates("EUR")


@pytest.mark.slow
def test_convert_never_loses_more_than_half_a_cent():
    for cents in range(0, 2_000_000, 7):
        amount = cents / 100
        assert abs(convert(amount, 0.92) - amount * 0.92) <= 0.005 + 1e-9


@pytest.mark.network
@pytest.mark.skipif(os.environ.get("OFFLINE") == "1", reason="OFFLINE=1 is set")
def test_fetch_rates_from_a_live_server():
    rates = fetch_rates("https://example.org/rates.txt")
    assert rates
