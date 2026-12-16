# --- slugs.py ---
import re


def slugify(title, limit=30):
    words = re.findall(r"[a-z0-9]+", title.lower())
    if not words:
        raise ValueError("title needs at least one letter or digit")
    slug = words[0][:limit]
    for word in words[1:]:
        if len(slug) + 1 + len(word) >= limit:
            break
        slug += "-" + word
    return slug

# --- test_slugs.py ---
import pytest

from slugs import slugify


@pytest.mark.parametrize(
    "title, expected",
    [
        ("Hello", "hello"),
        ("Hello World", "hello-world"),
        ("  Lots   of   spaces  ", "lots-of-spaces"),
        ("Tea & Biscuits!", "tea-biscuits"),
        ("Python 3.13 is out", "python-3-13-is-out"),
        ("A very long title that keeps on going and going", "a-very-long-title-that-keeps"),
        ("UPPER case", "upper-case"),
        pytest.param("Café crème", "cafe-creme", marks=pytest.mark.xfail(reason="accents are dropped")),
    ],
    ids=["one word", "two words", "extra spaces", "punctuation", "digits",
         "cut at a word", "uppercase", "accents"],
)
def test_slugify(title, expected):
    assert slugify(title) == expected


@pytest.mark.parametrize("title", ["", "!!! ???"], ids=["empty", "only punctuation"])
def test_slugify_refuses_titles_without_letters(title):
    with pytest.raises(ValueError, match="at least one letter"):
        slugify(title)
