# Writes a test file, runs pytest on it twice (each run in a fresh Python, as from a terminal)
# and prints both reports.
# On your computer, save the test file and run: pytest -q, then
# pytest -q "test_rates.py::test_price_in_euros"
import re, subprocess, sys
from pathlib import Path

Path("test_rates.py").write_text('''
_cache = {}

def load_rates():
    _cache.update({"EUR": 0.92, "GBP": 0.79})   # pretend this is a slow download

def price_in(currency, dollars):
    return round(dollars * _cache[currency], 2)

def test_load_rates():
    load_rates()
    assert _cache["GBP"] == 0.79

def test_price_in_euros():
    assert price_in("EUR", 10) == 9.2
''')

def pytest(*args):
    print("--- pytest", " ".join(args))
    run = subprocess.run([sys.executable, "-m", "pytest", "-p", "no:cacheprovider", *args],
                         capture_output=True, text=True)
    print(re.sub(r" in [\d.]+s", "", run.stdout).strip())
    print("exit code:", run.returncode)

pytest("-q", "test_rates.py")
pytest("-q", "--tb=short", "test_rates.py::test_price_in_euros")
