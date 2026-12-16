# --- src/integrity_guard/signing.py ---
import json
import os


def get_key():
    """The signing key from the environment."""


def save_signed(data, path, key):
    path.write_text(json.dumps(data))


def load_signed(path, key):
    return json.loads(path.read_text())
# --- tests/test_signing.py ---
from integrity_guard.signing import load_signed, save_signed
