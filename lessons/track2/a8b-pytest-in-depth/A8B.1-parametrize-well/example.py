# Writes a test file, runs pytest on it and prints the report.
# On your computer, save the test file and run: pytest -v
import contextlib, io, re
import pytest
from pathlib import Path

Path("test_price.py").write_text('''
import pytest

def total(prices, discount=0.0):
    """Sum of prices, minus a discount between 0 and 1, rounded to cents."""
    return round(sum(prices) * (1 - discount), 2)

@pytest.mark.parametrize(
    "prices, discount, expected",
    [
        ([], 0.0, 0.0),
        ([2.5], 0.0, 2.5),
        ([2.5, 2.5], 0.1, 4.5),
        pytest.param([10.0], 1.5, 0.0,
                     marks=pytest.mark.xfail(reason="discounts are not capped yet")),
    ],
    ids=["empty basket", "one item", "ten percent off", "discount over 100%"],
)
def test_total(prices, discount, expected):
    assert total(prices, discount) == expected
''')
out = io.StringIO()
with contextlib.redirect_stdout(out):
    code = pytest.main(["-v", "--no-header", "-p", "no:cacheprovider", "test_price.py"])
print(re.sub(r" in [\d.]+s", "", out.getvalue()).strip())
print("exit code:", code)
