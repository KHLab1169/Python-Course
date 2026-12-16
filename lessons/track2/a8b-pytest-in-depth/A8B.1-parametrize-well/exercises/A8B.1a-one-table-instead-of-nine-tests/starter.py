# --- slugs.py ---
def slugify(title):
    pass

# --- test_slugs.py ---
import pytest

from slugs import slugify


def test_one_word():
    assert slugify("Hello") == "hello"
