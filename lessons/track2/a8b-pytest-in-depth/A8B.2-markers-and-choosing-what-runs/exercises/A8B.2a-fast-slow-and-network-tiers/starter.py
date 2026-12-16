# --- money.py ---
def convert(amount, rate):
    pass


def parse_rates(text):
    pass


def fetch_rates(url):
    pass

# --- pyproject.toml ---
[tool.pytest.ini_options]
markers = []

# --- tests/test_money.py ---
import pytest

from money import convert, fetch_rates, parse_rates
