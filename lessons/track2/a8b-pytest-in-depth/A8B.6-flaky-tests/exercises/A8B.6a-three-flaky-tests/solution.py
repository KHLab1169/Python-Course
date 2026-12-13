# --- sessions.py ---
import random
import string

LIFETIME = 30 * 60  # seconds


class Sessions:
    def __init__(self, rng=None):
        self.rng = rng or random.Random()
        self.started = {}  # token -> (user, start time in seconds)

    def start(self, user, now):
        token = make_token(self.rng)
        self.started[token] = (user, now)
        return token

    def logout(self, token):
        self.started.pop(token, None)

    def is_valid(self, token, now, lifetime=LIFETIME):
        if token not in self.started:
            return False
        return now - self.started[token][1] < lifetime

    def count(self):
        return len(self.started)


def make_token(rng, size=6):
    """A code of letters and digits that always contains at least one digit."""
    chars = [rng.choice(string.ascii_letters + string.digits) for _ in range(size - 1)]
    chars.insert(rng.randrange(size), rng.choice(string.digits))
    return "".join(chars)

# --- test_sessions.py ---
import random

import pytest

from sessions import Sessions, make_token


@pytest.fixture
def sessions():
    return Sessions(random.Random(42))


def test_logout(sessions):
    token = sessions.start("ann", now=0)
    sessions.logout(token)
    assert not sessions.is_valid(token, now=1)


def test_session_count(sessions):
    sessions.start("ann", now=0)
    assert sessions.count() == 1


def test_valid_just_before_expiry(sessions):
    token = sessions.start("ann", now=1000)
    assert sessions.is_valid(token, now=1000 + 30 * 60 - 1)


def test_expired_at_thirty_minutes(sessions):
    token = sessions.start("ann", now=1000)
    assert not sessions.is_valid(token, now=1000 + 30 * 60)


def test_every_token_has_a_digit():
    rng = random.Random(7)
    tokens = [make_token(rng) for _ in range(5000)]
    assert all(any(c.isdigit() for c in t) and len(t) == 6 for t in tokens)
