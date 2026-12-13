# Writes pyproject.toml and a test file, then runs pytest twice and prints both reports.
# On your computer, save the files and run: pytest -m "not slow and not network"
import contextlib, io, re
import pytest
from pathlib import Path

Path("pyproject.toml").write_text('''
[tool.pytest.ini_options]
markers = [
    "slow: takes more than a second",
    "network: needs an internet connection",
]
addopts = "--strict-markers -p no:cacheprovider"
''')
Path("test_weather.py").write_text('''
import pytest

def to_fahrenheit(c):
    return c * 9 / 5 + 32

def test_freezing():
    assert to_fahrenheit(0) == 32

def test_boiling():
    assert to_fahrenheit(100) == 212

@pytest.mark.slow
def test_a_whole_year_of_readings():
    assert all(to_fahrenheit(c) > to_fahrenheit(c - 1) for c in range(-50, 50))

@pytest.mark.network
def test_live_forecast():
    raise AssertionError("would download a forecast")
''')
print("--- pytest -q -m \"not slow and not network\"")
ARGS = ["-q", "-m", "not slow and not network", "test_weather.py"]

out = io.StringIO()
with contextlib.redirect_stdout(out):
    code = pytest.main(ARGS)
print(re.sub(r" in [\d.]+s", "", out.getvalue()).strip())
print("exit code:", code)

Path("test_typo.py").write_text('''
import pytest

@pytest.mark.slwo
def test_typo_in_marker():
    assert True
''')
print("--- pytest -q test_typo.py")
ARGS = ["-q", "test_typo.py"]

out = io.StringIO()
with contextlib.redirect_stdout(out):
    code = pytest.main(ARGS)
print(re.sub(r" in [\d.]+s", "", out.getvalue()).strip())
print("exit code:", code)
