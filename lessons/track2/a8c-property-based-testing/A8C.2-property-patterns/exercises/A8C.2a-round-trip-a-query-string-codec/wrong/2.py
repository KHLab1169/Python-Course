import random

ALPHABET = "ab =&%+/?#é日"  # separators, escapes, spaces and non-ASCII, not only letters


def text(rng):
    return "".join(rng.choice(ALPHABET) for _ in range(rng.randint(1, 3)))


def check_codec(encode, decode):
    """Raise AssertionError unless decode(encode(pairs)) == pairs for generated lists of (key, value) pairs."""
    rng = random.Random(0)
    for _ in range(1000):
        pairs = [(text(rng), text(rng)) for _ in range(rng.randint(0, 4))]
        encoded = encode(pairs)
        assert isinstance(encoded, str), f"encode returned {type(encoded).__name__}, not a string, for {pairs}"
        back = decode(encoded)
        assert list(back) == pairs, f"{pairs} was encoded as {encoded!r} and came back as {back}"


if __name__ == "__main__":
    from urllib.parse import parse_qsl, urlencode

    check_codec(urlencode, lambda text: parse_qsl(text, keep_blank_values=True))
    print("the standard library's codec passes")
