# --- session.py ---
from datetime import datetime, timedelta


class Session:
    """A login session that expires after a period of inactivity.

    The clock is passed in, so tests can control time instead of patching datetime.
    """

    def __init__(self, idle_limit=timedelta(minutes=30), clock=datetime.now):
        self.idle_limit = idle_limit
        self.clock = clock
        self.last_seen = clock()

    def touch(self):
        self.last_seen = self.clock()

    def is_expired(self):
        return self.clock() - self.last_seen > self.idle_limit


# --- test_session.py ---
from datetime import datetime, timedelta

from session import Session


class FakeClock:
    def __init__(self, start):
        self.now = start

    def __call__(self):
        return self.now

    def advance(self, **kwargs):
        self.now += timedelta(**kwargs)


def make_session():
    clock = FakeClock(datetime(2026, 1, 1, 9, 0))
    return Session(idle_limit=timedelta(minutes=30), clock=clock), clock


def test_fresh_session_is_active():
    session, _ = make_session()
    assert not session.is_expired()


def test_exactly_at_limit_is_still_active():
    session, clock = make_session()
    clock.advance(minutes=30)
    assert not session.is_expired()


def test_expires_after_limit():
    session, clock = make_session()
    clock.advance(minutes=30, seconds=1)
    assert session.is_expired()


def test_touch_resets_the_timer():
    session, clock = make_session()
    clock.advance(minutes=25)
    session.touch()
    clock.advance(minutes=25)
    assert not session.is_expired()