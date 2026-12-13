# --- pyproject.toml ---
[build-system]
requires = ["setuptools>=69"]
build-backend = "setuptools.build_meta"

[project]
name = "intrusion-watch"
version = "0.1.0"
description = "Flag suspicious patterns in your own SSH and web server logs"
requires-python = ">=3.12"

[project.scripts]
intrusion-watch = "intrusion_watch.cli:main"

[tool.setuptools.packages.find]
where = ["src"]

[tool.ruff]
line-length = 120

[tool.ruff.lint]
select = ["E", "F", "W", "I", "B", "UP", "SIM"]

[tool.ruff.lint.isort]
known-first-party = ["intrusion_watch"]

[tool.mypy]
python_version = "3.12"
warn_unused_ignores = true

[tool.pytest.ini_options]
pythonpath = ["src"]
testpaths = ["tests"]

# --- src/intrusion_watch/__init__.py ---
"""Flag suspicious patterns in your own server logs."""

__version__ = "0.1.0"

# --- src/intrusion_watch/cli.py ---
"""Command-line entry point. Subcommands arrive in S1.2 and S1.3."""

import argparse

from intrusion_watch import __version__


def main(argv: list[str] | None = None) -> int:
    """Run the command line and return an exit code."""
    parser = argparse.ArgumentParser(
        prog="intrusion-watch",
        description="Flag suspicious patterns in your own server logs.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.parse_args(argv)
    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# --- sample_logs/auth.log ---
Nov  3 21:14:01 web1 sshd[2101]: Failed password for invalid user admin from 203.0.113.7 port 51522 ssh2
Nov  3 21:14:04 web1 sshd[2101]: Failed password for invalid user oracle from 203.0.113.7 port 51530 ssh2
Nov  3 21:14:07 web1 sshd[2104]: Failed password for root from 203.0.113.7 port 51544 ssh2
Nov  3 21:14:10 web1 sshd[2104]: Failed password for invalid user test from 203.0.113.7 port 51551 ssh2
Nov  3 21:14:13 web1 sshd[2107]: Failed password for root from 203.0.113.7 port 51560 ssh2
Nov  3 21:14:16 web1 sshd[2107]: Failed password for invalid user guest from 203.0.113.7 port 51571 ssh2
Nov  3 21:15:30 web1 sshd[2150]: Failed password for noor from 192.0.2.10 port 50011 ssh2
Nov  3 21:15:36 web1 sshd[2150]: Accepted password for noor from 192.0.2.10 port 50011 ssh2
Nov  3 21:16:02 web1 sshd[2171]: Invalid user ubuntu from 198.51.100.40 port 40022
Nov  3 21:16:03 web1 CRON[2172]: pam_unix(cron:session): session opened for user root
Nov  3 21:20:11 web1 sshd[2301]: Accepted publickey for noor from 192.0.2.10 port 50022 ssh2

# --- sample_logs/access.log ---
192.0.2.10 - - [03/Nov/2026:21:15:01 -0500] "GET / HTTP/1.1" 200 1024 "-" "Mozilla/5.0"
192.0.2.10 - - [03/Nov/2026:21:15:02 -0500] "GET /about HTTP/1.1" 200 2048 "-" "Mozilla/5.0"
198.51.100.77 - - [03/Nov/2026:21:17:00 -0500] "GET /old/page-1 HTTP/1.1" 404 153 "-" "curl/8.5"
198.51.100.77 - - [03/Nov/2026:21:17:02 -0500] "GET /old/page-2 HTTP/1.1" 404 153 "-" "curl/8.5"
198.51.100.77 - - [03/Nov/2026:21:17:04 -0500] "GET /old/page-3 HTTP/1.1" 404 153 "-" "curl/8.5"
198.51.100.77 - - [03/Nov/2026:21:17:06 -0500] "GET /old/page-4 HTTP/1.1" 404 153 "-" "curl/8.5"
198.51.100.77 - - [03/Nov/2026:21:17:08 -0500] "GET /old/page-5 HTTP/1.1" 404 153 "-" "curl/8.5"
198.51.100.77 - - [03/Nov/2026:21:17:10 -0500] "GET /old/page-6 HTTP/1.1" 404 153 "-" "curl/8.5"
198.51.100.77 - - [03/Nov/2026:21:17:12 -0500] "GET /old/page-7 HTTP/1.1" 404 153 "-" "curl/8.5"
198.51.100.77 - - [03/Nov/2026:21:17:14 -0500] "GET /old/page-8 HTTP/1.1" 404 153 "-" "curl/8.5"
198.51.100.77 - - [03/Nov/2026:21:17:16 -0500] "GET /old/page-9 HTTP/1.1" 404 153 "-" "curl/8.5"
198.51.100.77 - - [03/Nov/2026:21:17:18 -0500] "GET /old/page-10 HTTP/1.1" 404 153 "-" "curl/8.5"
198.51.100.77 - - [03/Nov/2026:21:17:20 -0500] "GET /old/page-11 HTTP/1.1" 404 153 "-" "curl/8.5"
198.51.100.77 - - [03/Nov/2026:21:17:22 -0500] "GET /old/page-12 HTTP/1.1" 404 153 "-" "curl/8.5"
192.0.2.10 - - [03/Nov/2026:21:17:30 -0500] "GET /missing.png HTTP/1.1" 404 153 "-" "Mozilla/5.0"
198.51.100.90 - - [03/Nov/2026:21:18:00 -0500] "POST /login HTTP/1.1" 401 64 "-" "Mozilla/5.0"
198.51.100.90 - - [03/Nov/2026:21:18:05 -0500] "POST /login HTTP/1.1" 401 64 "-" "Mozilla/5.0"
198.51.100.90 - - [03/Nov/2026:21:18:09 -0500] "POST /login HTTP/1.1" 401 64 "-" "Mozilla/5.0"
this line is not in any log format

# --- tests/test_smoke.py ---
from intrusion_watch import __version__
from intrusion_watch.cli import main


def test_version() -> None:
    assert __version__ == "0.1.0"


def test_help_runs(capsys) -> None:
    assert main([]) == 0
    assert "intrusion-watch" in capsys.readouterr().out

# --- $ terminal ---
# git init intrusion-watch && cd intrusion-watch
# python -m venv .venv && source .venv/bin/activate
# pip install -e . pytest
# pytest -q
# git add . && git commit -m "Project skeleton with sample logs"