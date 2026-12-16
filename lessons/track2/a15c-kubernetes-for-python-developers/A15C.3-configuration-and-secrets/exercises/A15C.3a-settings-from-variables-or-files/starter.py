# --- config.py ---
def load_config(env):
    return {"SECRET_KEY": env["SECRET_KEY"]}
# --- test_config.py ---
import pytest

from config import load_config
