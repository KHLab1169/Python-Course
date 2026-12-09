"""Shannon entropy and a token detector tuned on sample data."""
import math
import random
import re
import string
from collections import Counter

HEX = re.compile(r"[0-9a-fA-F]+")
B64ISH = re.compile(r"[A-Za-z0-9_\-+/=]+")


def shannon_entropy(s: str) -> float:
    """Bits per character: 0 for 'aaaa', up to log2(alphabet size) for random text."""
    if not s:
        return 0.0
    n = len(s)
    return -sum(c / n * math.log2(c / n) for c in Counter(s).values())


def looks_random(s: str) -> bool:
    """True when s looks like a generated token rather than a human-written string."""
    if len(s) < 20:
        return False
    h = shannon_entropy(s)
    if HEX.fullmatch(s):
        return h >= 3.0          # hex can never go above 4 bits per char
    if B64ISH.fullmatch(s) and any(ch.isdigit() for ch in s) and any(ch.isalpha() for ch in s):
        return h >= 4.3
    return False                 # spaces, colons, dots: written by a person


WORDS = ["configuration_settings", "localhost:5432/postgres", "INFO_LEVEL_DEBUG_MODE",
         "the_quick_brown_fox_jumps", "application/json; charset=utf-8",
         "https://example.com/api/v1/users", "release-2026-11-03-hotfix"]

rng = random.Random(7)  # fixed seed so the table is the same on every run
TOKENS = ["".join(rng.choice(string.ascii_letters + string.digits + "-_") for _ in range(32))
          for _ in range(3)]
TOKENS += ["".join(rng.choice("0123456789abcdef") for _ in range(40)) for _ in range(3)]

if __name__ == "__main__":
    print(f"{'entropy':>7}  {'flagged':<7}  string")
    for s in WORDS + TOKENS:
        print(f"{shannon_entropy(s):7.2f}  {str(looks_random(s)):<7}  {s}")
    assert not any(looks_random(w) for w in WORDS)
    assert all(looks_random(t) for t in TOKENS)