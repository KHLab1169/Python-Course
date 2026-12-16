# --- policy.toml ---
[[watch]]
path = "sample_protected/etc"

# --- src/integrity_guard/policy.py ---
import tomllib


class PolicyError(ValueError):
    """The policy file is missing something or has a bad value."""


def load_policy(path):
    """Read and check a TOML policy."""
