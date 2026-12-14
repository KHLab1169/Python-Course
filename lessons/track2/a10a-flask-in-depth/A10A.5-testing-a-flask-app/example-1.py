# Uses notes/ from lesson A10A.4.
# --- test_safe_next.py ---
import pytest

from notes import create_app
from notes.auth import safe_next
from notes.config import TestingConfig


@pytest.mark.parametrize(
    "target, expected",
    [
        ("/notes", "/notes"),
        ("/", "/"),
        (None, "/"),
        ("", "/"),
        ("//evil.example", "/"),
        ("/\\evil.example", "/"),
        ("/\t/evil.example", "/"),
        ("https://evil.example/", "/"),
        ("javascript:alert(1)", "/"),
    ],
)
def test_safe_next(target, expected):
    with create_app(TestingConfig).test_request_context():
        assert safe_next(target) == expected
