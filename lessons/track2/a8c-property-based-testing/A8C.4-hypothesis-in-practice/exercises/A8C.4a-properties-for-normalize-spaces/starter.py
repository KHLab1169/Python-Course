from hypothesis import given, strategies as st


def normalize_spaces(text):
    """Collapse every run of whitespace to one space, and remove whitespace at both ends."""
    return " ".join(text.split())


@given(st.text())
def test_returns_a_string(text):
    assert isinstance(normalize_spaces(text), str)
