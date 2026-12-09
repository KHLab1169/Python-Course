import re
from functools import reduce


def compose(*funcs):
    """compose(f, g, h)(x) == f(g(h(x))). The rightmost function runs first."""
    def compose_two(f, g):
        return lambda x: f(g(x))
    return reduce(compose_two, funcs, lambda x: x)


def collapse_spaces(text):
    return re.sub(r"\s+", " ", text)


def drop_punctuation(text):
    return re.sub(r"[^\w\s]", "", text)


clean = compose(str.strip, collapse_spaces, drop_punctuation, str.lower)

if __name__ == "__main__":
    raw = "  Hello,   WORLD!!  This is   Python. "
    print(repr(clean(raw)))
    assert clean(raw) == "hello world this is python"
    assert compose()(42) == 42
