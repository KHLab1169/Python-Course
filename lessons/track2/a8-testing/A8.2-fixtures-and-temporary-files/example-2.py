import contextlib, io, re
import pytest
from pathlib import Path

Path("test_scope.py").write_text('''
import pytest

calls = {"session": 0, "function": 0}

@pytest.fixture(scope="session")
def database():
    calls["session"] += 1
    return {"users": ["ada", "ben"]}

@pytest.fixture
def cart():
    calls["function"] += 1
    return []

@pytest.mark.parametrize("n", range(4))
def test_uses_both(database, cart, n):
    cart.append(n)
    assert len(cart) == 1 and "ada" in database["users"]

def test_counts():
    print(f"session fixture ran {calls['session']}x, function fixture ran {calls['function']}x")
''')
out = io.StringIO()
with contextlib.redirect_stdout(out):
    pytest.main(["-q", "-s", "-p", "no:cacheprovider", "test_scope.py"])
print(re.sub(r" in [\d.]+s", "", out.getvalue()).strip())