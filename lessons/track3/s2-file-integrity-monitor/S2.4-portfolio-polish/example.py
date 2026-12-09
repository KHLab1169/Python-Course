# test_example.py: run with  pytest -q test_example.py
import os
from pathlib import Path

import pytest


def read_key() -> str:
    key = os.environ.get("INTEGRITY_GUARD_KEY", "")
    if len(key) < 16:
        raise RuntimeError("key missing or too short")
    return key


def test_key_from_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("INTEGRITY_GUARD_KEY", "x" * 16)  # undone after the test
    assert read_key() == "x" * 16


def test_missing_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("INTEGRITY_GUARD_KEY", raising=False)
    with pytest.raises(RuntimeError, match="missing"):
        read_key()


def test_files_are_isolated(tmp_path: Path) -> None:
    (tmp_path / "app.conf").write_text("port = 8080\n")  # a fresh folder per test
    assert len(list(tmp_path.iterdir())) == 1