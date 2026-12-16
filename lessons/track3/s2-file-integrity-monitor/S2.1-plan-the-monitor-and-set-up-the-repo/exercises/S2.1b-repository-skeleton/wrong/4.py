# --- pyproject.toml ---
[build-system]
requires = ["setuptools>=69"]
build-backend = "setuptools.build_meta"

[project]
name = "integrity-guard"
version = "0.1.0"
description = "Detect unexpected changes to important files on your own machines"
requires-python = ">=3.12"

[project.optional-dependencies]
watch = ["watchdog>=4"]

[project.scripts]
integrity-guard = "integrity_guard.cli:main"

[tool.setuptools.packages.find]
where = ["src"]

[tool.ruff]
line-length = 120

[tool.ruff.lint]
select = ["E", "F", "W", "I", "B", "UP", "SIM"]

[tool.ruff.lint.isort]
known-first-party = ["integrity_guard"]

[tool.mypy]
python_version = "3.12"
warn_unused_ignores = true

[tool.pytest.ini_options]
pythonpath = ["src"]
testpaths = ["tests"]

# --- src/integrity_guard/__init__.py ---
"""Detect unexpected changes to important files."""

__version__ = "0.1.0"

# --- src/integrity_guard/cli.py ---
"""Command-line entry point. The init, check and watch commands arrive in S2.4."""

import argparse

from integrity_guard import __version__


def main(argv: list[str] | None = None) -> int:
    """Run the command line and return an exit code."""
    parser = argparse.ArgumentParser(
        prog="integrity-guard",
        description="Detect unexpected changes to important files.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.parse_args(argv)
    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# --- sample_protected/etc/app.conf ---
[server]
port = 8080
debug = false

# --- sample_protected/etc/users.conf ---
noor = admin
guest = read-only

# --- sample_protected/www/index.html ---
<!doctype html>
<title>Home</title>
<h1>Hello from my homelab</h1>

# --- sample_protected/www/cache/page.html ---
<p>cached copy, changes all the time and is ignored by the policy</p>

# --- tests/test_smoke.py ---
from pathlib import Path

from integrity_guard import __version__
from integrity_guard.cli import main
from integrity_guard.policy import load_policy

ROOT = Path(__file__).parent.parent


def check_version() -> None:
    assert __version__ == "0.1.0"


def check_help_runs(capsys) -> None:
    assert main([]) == 0
    assert "integrity-guard" in capsys.readouterr().out


def check_sample_policy_loads() -> None:
    policy = load_policy(ROOT / "policy.toml")
    assert [r.priority for r in policy.rules] == ["high", "normal"]

# --- $ terminal ---
# git init integrity-guard && cd integrity-guard
# python -m venv .venv && source .venv/bin/activate
# pip install -e ".[watch]" pytest
# pytest -q
# git add . && git commit -m "Project skeleton, policy and sample files"