# --- src/integrity_guard/baseline.py ---
import hashlib
import json
from pathlib import Path


def hash_file(path):
    """SHA-256 of a file, read in chunks."""


def record_for(path):
    """The sha256, size, mode and mtime of one file."""


def iter_files(folder, ignore=()):
    """The files under a folder, without symlinks or ignored paths."""
    return Path(folder).rglob("*")


def save_baseline(records, path):
    pass


def load_baseline(path):
    pass
# --- tests/test_baseline.py ---
from integrity_guard.baseline import hash_file
