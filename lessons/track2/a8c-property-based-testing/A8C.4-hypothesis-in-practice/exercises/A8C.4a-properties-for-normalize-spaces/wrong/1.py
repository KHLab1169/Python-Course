from hypothesis import given, strategies as st


def normalize_spaces(text):
    return " ".join(text.split())


@given(st.text())
def test_returns_a_string(text):
    assert isinstance(normalize_spaces(text), str)
