# Writes conftest.py and a test file, runs pytest twice and prints both reports.
# On your computer, save the files and run: pytest -q -rs, then pytest -q --runslow
import contextlib, io, re
import pytest
from pathlib import Path

Path("conftest.py").write_text('''
import pytest

def pytest_addoption(parser):
    parser.addoption("--runslow", action="store_true", help="also run tests marked slow")

def pytest_configure(config):
    config.addinivalue_line("markers", "slow: takes a while; skipped unless --runslow")

def pytest_collection_modifyitems(config, items):
    if config.getoption("--runslow"):
        return
    skip = pytest.mark.skip(reason="slow: add --runslow to run it")
    for item in items:
        if "slow" in item.keywords:
            item.add_marker(skip)
''')
Path("test_primes.py").write_text('''
import pytest

def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))

def test_small_primes():
    assert [n for n in range(20) if is_prime(n)] == [2, 3, 5, 7, 11, 13, 17, 19]

@pytest.mark.slow
def test_count_primes_below_a_million():
    assert sum(is_prime(n) for n in range(1_000_000)) == 78498
''')
print("--- pytest -q -rs --strict-markers")
ARGS = ["-q", "-rs", "--strict-markers", "-p", "no:cacheprovider", "test_primes.py"]

out = io.StringIO()
with contextlib.redirect_stdout(out):
    code = pytest.main(ARGS)
print(re.sub(r" in [\d.]+s", "", out.getvalue()).strip())
print("exit code:", code)

print("--- pytest -q --runslow")
ARGS = ["-q", "--runslow", "-p", "no:cacheprovider", "test_primes.py"]

out = io.StringIO()
with contextlib.redirect_stdout(out):
    code = pytest.main(ARGS)
print(re.sub(r" in [\d.]+s", "", out.getvalue()).strip())
print("exit code:", code)
