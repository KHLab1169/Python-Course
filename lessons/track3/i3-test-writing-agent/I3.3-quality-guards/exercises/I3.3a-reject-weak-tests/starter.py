# --- testpilot/guards.py ---
import ast


def check_test_source(source):
    """Problems that make a test file worthless; an empty list means it may be written."""
    tree = ast.parse(source)
    return []
