# --- text.py ---
def average_word_length(text):
    words = text.split()
    if not words:
        return 0
    return sum(len(w) for w in words) / len(words)  # bug 21: crashes on "", which has no words


def title_case(text):
    return text.title()  # bug 22: "it's" becomes "It'S"


def truncate(text, width):
    if width <= 0:
        return ""
    return text if len(text) <= width else text[: width - 1] + "…"

# --- pyproject.toml ---
[tool.pytest.ini_options]
xfail_strict = true
addopts = "-rxX"

# --- test_text.py ---
import pytest

from text import average_word_length, title_case, truncate


@pytest.mark.xfail(reason="bug 21: empty text divides by zero", raises=ZeroDivisionError)
def test_average_word_length_of_empty_text():
    assert average_word_length("") == 0


@pytest.mark.xfail(reason="bug 22: str.title() capitalises after apostrophes")
def test_title_case_keeps_its_lowercase():
    assert title_case("it's tea time") == "It's Tea Time"


# The xfail mark that was here failed the run once xfail_strict was on: bug 23 is fixed.
def test_truncate_to_zero_is_empty():
    assert truncate("hello", 0) == ""


def test_truncate_adds_an_ellipsis():
    assert truncate("hello world", 6) == "hello…"
