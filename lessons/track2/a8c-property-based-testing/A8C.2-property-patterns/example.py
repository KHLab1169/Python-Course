import random
from urllib.parse import parse_qsl, urlencode


def naive_encode(pairs):
    return "&".join(f"{k}={v}" for k, v in pairs)


def naive_decode(text):
    return [tuple(part.split("=", 1)) for part in text.split("&")] if text else []


def safe_decode(text):
    return parse_qsl(text, keep_blank_values=True)


def round_trip_check(encode, decode, seed=0):
    rng = random.Random(seed)
    alphabet = "ab =&%+/?é日"
    for _ in range(500):
        pairs = [
            ("".join(rng.choice(alphabet) for _ in range(rng.randint(0, 3))), "".join(rng.choice(alphabet) for _ in range(rng.randint(0, 3))))
            for _ in range(rng.randint(0, 3))
        ]
        back = decode(encode(pairs))
        if back != pairs:
            return f"counterexample {pairs} came back as {back}"
    return "no counterexample"


print("naive:", round_trip_check(naive_encode, naive_decode))
print("standard library:", round_trip_check(urlencode, safe_decode))
