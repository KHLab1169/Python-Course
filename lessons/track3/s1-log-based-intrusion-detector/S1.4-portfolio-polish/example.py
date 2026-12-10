# test_example.py: run with  pytest -q test_example.py
from pathlib import Path

import pytest


@pytest.fixture
def auth_log(tmp_path: Path) -> Path:
    """Each test gets its own throwaway log file."""
    log = tmp_path / "auth.log"
    log.write_text("Nov  3 21:14:01 web1 sshd[1]: Failed password for root from 203.0.113.7 port 1 ssh2\n")
    return log


@pytest.mark.parametrize("extra_lines, expected", [(0, 1), (4, 5)])
def test_line_count(auth_log: Path, extra_lines: int, expected: int) -> None:
    with auth_log.open("a") as f:
        f.write("x\n" * extra_lines)
    assert len(auth_log.read_text().splitlines()) == expected