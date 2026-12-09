import contextlib, io, re
import pytest
from pathlib import Path

Path("conftest.py").write_text('''
import pytest

@pytest.fixture
def log():
    events = []
    yield events
    print(f"  [cleanup] {len(events)} events recorded")
''')
Path("test_config.py").write_text('''
import os, pytest

def load_config(path):
    level = os.environ.get("APP_LEVEL", "INFO")
    lines = [l for l in path.read_text().splitlines() if l and not l.startswith("#")]
    return dict(l.split("=", 1) for l in lines) | {"level": level}

@pytest.fixture
def config_file(tmp_path):
    path = tmp_path / "app.cfg"
    path.write_text("# settings\\nname=demo\\nport=8080\\n")
    return path

def test_reads_file(config_file, log):
    log.append("read")
    assert load_config(config_file) == {"name": "demo", "port": "8080", "level": "INFO"}

def test_env_overrides_level(config_file, monkeypatch, log):
    monkeypatch.setenv("APP_LEVEL", "DEBUG")
    log.extend(["setenv", "read"])
    assert load_config(config_file)["level"] == "DEBUG"

def test_env_is_restored():
    assert os.environ.get("APP_LEVEL") is None
''')
out = io.StringIO()
with contextlib.redirect_stdout(out):
    code = pytest.main(["-q", "-s", "-p", "no:cacheprovider", "test_config.py"])
print(re.sub(r" in [\d.]+s", "", out.getvalue()).strip())
print("exit code:", code)