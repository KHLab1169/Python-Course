# --- settings.py ---
import os
from pathlib import Path


class ConfigError(Exception):
    pass


def load_settings():
    """Read settings from the environment. API_KEY is required."""
    try:
        api_key = os.environ["API_KEY"]
    except KeyError:
        raise ConfigError("API_KEY is not set") from None
    return {
        "api_key": api_key,
        "debug": os.environ.get("DEBUG", "0") == "1",
        "timeout": float(os.environ.get("TIMEOUT", "5")),
    }


def find_project_root(start="."):
    """Walk up from start until a folder containing pyproject.toml is found."""
    here = Path(start).resolve()
    for folder in [here, *here.parents]:
        if (folder / "pyproject.toml").exists():
            return folder
    raise FileNotFoundError("no pyproject.toml found")


# --- conftest.py ---
# Fixtures defined here are available to every test file in this folder
# and below, with no import needed.
import pytest


@pytest.fixture
def clean_env(monkeypatch):
    """Remove our variables so each test starts from a known state."""
    for name in ("API_KEY", "DEBUG", "TIMEOUT"):
        monkeypatch.delenv(name, raising=False)
    return monkeypatch


@pytest.fixture
def project(tmp_path, monkeypatch):
    """A fake project tree, with the working directory set inside it."""
    (tmp_path / "pyproject.toml").write_text("[project]\nname = 'demo'\n")
    inner = tmp_path / "src" / "demo"
    inner.mkdir(parents=True)
    monkeypatch.chdir(inner)  # undone automatically after the test
    return tmp_path


# --- test_settings.py ---
import pytest

from settings import ConfigError, find_project_root, load_settings


def test_missing_api_key(clean_env):
    with pytest.raises(ConfigError, match="API_KEY"):
        load_settings()


def test_defaults(clean_env):
    clean_env.setenv("API_KEY", "secret")
    assert load_settings() == {"api_key": "secret", "debug": False, "timeout": 5.0}


def test_overrides(clean_env):
    clean_env.setenv("API_KEY", "secret")
    clean_env.setenv("DEBUG", "1")
    clean_env.setenv("TIMEOUT", "2.5")
    settings = load_settings()
    assert settings["debug"] is True
    assert settings["timeout"] == 2.5


def test_find_root_from_nested_folder(project):
    assert find_project_root() == project


def test_find_root_fails_outside_project(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    with pytest.raises(FileNotFoundError):
        find_project_root()