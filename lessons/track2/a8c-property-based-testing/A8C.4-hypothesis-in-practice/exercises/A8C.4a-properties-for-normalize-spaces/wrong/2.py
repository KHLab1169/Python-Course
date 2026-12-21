from hypothesis import given, strategies as st


def normalize_spaces(text):
    """Collapse every run of whitespace to one space, and remove whitespace at both ends."""
    return " ".join(text.split())


MESSY = st.text(alphabet="abcdefghij ", max_size=12)  # whitespace runs are what break it


@given(MESSY)
def test_no_whitespace_at_the_ends(text):
    result = normalize_spaces(text)
    assert result == result.strip()


@given(MESSY)
def test_only_single_spaces(text):
    result = normalize_spaces(text)
    assert "  " not in result and "\t" not in result and "\n" not in result


@given(MESSY)
def test_words_are_kept(text):
    assert normalize_spaces(text).split(" ") == (text.split() or [""])


@given(MESSY)
def test_idempotent(text):
    once = normalize_spaces(text)
    assert normalize_spaces(once) == once
