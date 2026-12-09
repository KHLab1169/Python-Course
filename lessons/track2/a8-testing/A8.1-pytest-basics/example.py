# test_slugify.py  -- run with: pytest -q test_slugify.py
import pytest


def slugify(title: str) -> str:
    if not title.strip():
        raise ValueError("title is empty")
    words = title.lower().split()
    return "-".join(word.strip(".,!?") for word in words)


def test_basic():
    assert slugify("Hello World") == "hello-world"


def test_punctuation_is_dropped():
    assert slugify("Ready, set, go!") == "ready-set-go"


def test_empty_title_raises():
    with pytest.raises(ValueError, match="empty"):
        slugify("   ")