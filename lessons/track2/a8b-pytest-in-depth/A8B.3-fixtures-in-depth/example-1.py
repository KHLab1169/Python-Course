# Writes test files, runs pytest twice and prints both reports.
# On your computer, save the files and run pytest in each folder.
import contextlib, io, re
import pytest
from pathlib import Path

Path("scope").mkdir()
Path("scope/test_cache.py").write_text('''
import pytest

@pytest.fixture(scope="session")
def cache_dir(tmp_path):
    return tmp_path / "cache"

def test_uses_cache(cache_dir):
    assert cache_dir.name == "cache"
''')
print("--- a session fixture that asks for tmp_path")
ARGS = ["-q", "-p", "no:cacheprovider", "scope"]

out = io.StringIO()
with contextlib.redirect_stdout(out):
    code = pytest.main(ARGS)
text = re.sub(r" in [\d.]+s", "", out.getvalue())
print(re.sub(r"\S*/site-packages/", ".../site-packages/", text).strip())  # where pytest is installed
print("exit code:", code)

Path("tests/api").mkdir(parents=True)
Path("tests/conftest.py").write_text('''
import pytest

@pytest.fixture
def user():
    return {"name": "ann", "roles": ["reader"]}
''')
Path("tests/test_pages.py").write_text('''
def test_reader(user):
    assert user["roles"] == ["reader"]
''')
Path("tests/api/conftest.py").write_text('''
import pytest

@pytest.fixture
def user(user):                      # the outer user, extended for this folder
    return {**user, "roles": user["roles"] + ["api"]}
''')
Path("tests/api/test_tokens.py").write_text('''
def test_api_user(user):
    assert user["roles"] == ["reader", "api"]
''')
print("--- an override in tests/api/conftest.py")
ARGS = ["-v", "--no-header", "-p", "no:cacheprovider", "tests"]

out = io.StringIO()
with contextlib.redirect_stdout(out):
    code = pytest.main(ARGS)
text = re.sub(r" in [\d.]+s", "", out.getvalue())
print(re.sub(r"\S*/site-packages/", ".../site-packages/", text).strip())  # where pytest is installed
print("exit code:", code)
