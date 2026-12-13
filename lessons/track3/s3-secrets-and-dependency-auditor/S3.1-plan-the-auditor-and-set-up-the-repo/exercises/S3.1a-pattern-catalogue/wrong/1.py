"""Regular expressions for common credential formats, with self-tests."""
import re

PATTERNS: dict[str, re.Pattern[str]] = {
    "aws-access-key-id": re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b"),
    "github-token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{36}\b"),
    "slack-token": re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,72}\b"),
    "stripe-secret-key": re.compile(r"\bsk_(?:live|test)_[A-Za-z0-9]{24,99}\b"),
    "private-key-block": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
    "password-assignment": re.compile(
        r"""(?i)\b(?:password|passwd|pwd|secret)\s*[:=]\s*["']([^"'\s]{8,})["']"""
    ),
}


def find(text: str) -> list[tuple[str, str]]:
    """Return (rule, matched value) for every match in text."""
    hits = []
    for rule, pattern in PATTERNS.items():
        for m in pattern.finditer(text):
            # Rules with a capture group report only the value, not the whole line
            hits.append((rule, m.group(m.lastindex or 0)))
    return hits


# Fake values are assembled from pieces so this file never contains a
# complete token that another scanner (or GitHub push protection) would flag.
FAKE = {
    "aws-access-key-id": "AKIA" + "IOSFODNN7EXAMPLE",
    "github-token": "ghp_" + "x" * 36,
    "slack-token": "xoxb-" + "0" * 12 + "-fake",
    "stripe-secret-key": "sk_live_" + "0" * 24,
    "private-key-block": "-----BEGIN " + "RSA PRIVATE KEY-----",
    "password-assignment": 'password = "' + "correct-horse-battery" + '"',
}

LOOK_ALIKES = [
    "AKIA is only a prefix",            # too short
    "ghp_short",                        # too short
    "sk_test_" + "0" * 24,              # test keys are not live secrets
    "-----BEGIN PUBLIC KEY-----",       # public keys are meant to be shared
    'password = ""',                    # empty literal
    "password = get_password()",        # not a literal at all
]

if __name__ == "__main__":
    for rule, value in FAKE.items():
        found = [r for r, _ in find(value)]
        assert rule in found, (rule, found)
        print(f"caught   {rule}")
    for text in LOOK_ALIKES:
        assert find(text) == [], (text, find(text))
        print(f"ignored  {text!r}")
