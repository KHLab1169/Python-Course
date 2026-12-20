import random


def check_codec(encode, decode):
    rng = random.Random(0)
    for _ in range(100):
        pairs = [("key", "value")]
        assert list(decode(encode(pairs))) == pairs
