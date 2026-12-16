# --- pyproject.toml ---
[project]
name = "integrity-guard"
version = "0.1.0"

# --- src/integrity_guard/__init__.py ---
__version__ = "0.1.0"

# --- src/integrity_guard/cli.py ---
import argparse

# --- tests/test_smoke.py ---
from integrity_guard import __version__
