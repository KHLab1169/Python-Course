# --- pyproject.toml ---
[tool.pytest.ini_options]
testpaths = ["tests"]
pythonpath = ["src"]
markers = [
    "integration: touches real files; run with pytest -m integration",
]
addopts = "--strict-markers -ra"

# --- src/booking.py ---
import json
import time
from datetime import date


class BookingError(Exception):
    pass


def send_email(user, text):
    time.sleep(0.2)  # pretend to talk to a mail server


class Calendar:
    def __init__(self, rooms, notify=None):
        self.rooms = set(rooms)
        self.bookings = {}  # (room, day) -> user
        self.notify = notify or send_email

    def book(self, room, day, user, today=None):
        today = today or date.today()
        if room not in self.rooms:
            raise BookingError(f"no room called {room!r}")
        if day < today:
            raise BookingError("can't book a day in the past")
        if (room, day) in self.bookings:
            raise BookingError(f"{room} is taken on {day}")
        self.bookings[(room, day)] = user
        self.notify(user, f"Booked {room} on {day}")

    def cancel(self, room, day, user):
        if self.bookings.get((room, day)) != user:
            raise BookingError("that isn't your booking")
        del self.bookings[(room, day)]

    def free_rooms(self, day):
        return sorted(r for r in self.rooms if (r, day) not in self.bookings)

    def save(self, path):
        rows = [[r, d.isoformat(), u] for (r, d), u in sorted(self.bookings.items())]
        with open(path, "w") as f:
            json.dump(rows, f)

    @classmethod
    def load(cls, rooms, path, notify=None):
        cal = cls(rooms, notify)
        with open(path) as f:
            for room, day, user in json.load(f):
                cal.bookings[(room, date.fromisoformat(day))] = user
        return cal

# --- tests/conftest.py ---
from datetime import date

import pytest

from booking import Calendar

ROOMS = ["Ash", "Birch", "Cedar"]


@pytest.fixture
def today():
    return date(2026, 3, 10)


class Notifier:
    def __init__(self):
        self.sent = []

    def __call__(self, user, text):
        self.sent.append((user, text))


@pytest.fixture
def notifier():
    return Notifier()


@pytest.fixture
def make_calendar(notifier):
    def make(rooms=ROOMS, bookings=()):
        cal = Calendar(rooms, notify=notifier)
        for room, day, user in bookings:
            cal.bookings[(room, day)] = user
        return cal

    return make

# --- tests/unit/test_booking.py ---
from datetime import timedelta

import pytest

from booking import BookingError


def test_booking_a_free_room(make_calendar, today):
    cal = make_calendar()
    cal.book("Ash", today, "ann", today=today)
    assert cal.free_rooms(today) == ["Birch", "Cedar"]


def test_booking_sends_a_confirmation(make_calendar, notifier, today):
    make_calendar().book("Ash", today, "ann", today=today)
    assert notifier.sent == [("ann", f"Booked Ash on {today}")]


@pytest.mark.parametrize(
    "room, days_ahead, match",
    [
        ("Oak", 1, "no room called 'Oak'"),
        ("", 1, "no room called ''"),
        ("Ash", -1, "in the past"),
        ("Birch", 2, "Birch is taken"),
    ],
    ids=["unknown room", "empty room name", "yesterday", "taken"],
)
def test_refused_bookings(make_calendar, notifier, today, room, days_ahead, match):
    day = today + timedelta(days=days_ahead)
    cal = make_calendar(bookings=[("Birch", today + timedelta(days=2), "bob")])
    with pytest.raises(BookingError, match=match):
        cal.book(room, day, "ann", today=today)
    assert notifier.sent == []


def test_cancel_frees_the_room(make_calendar, today):
    cal = make_calendar(bookings=[("Ash", today, "ann")])
    cal.cancel("Ash", today, "ann")
    assert cal.free_rooms(today) == ["Ash", "Birch", "Cedar"]


@pytest.mark.parametrize("booked_by", ["bob", None], ids=["someone else's", "nobody's"])
def test_cannot_cancel_a_booking_that_isnt_yours(make_calendar, today, booked_by):
    cal = make_calendar(bookings=[("Cedar", today, booked_by)] if booked_by else [])
    with pytest.raises(BookingError, match="isn't your booking"):
        cal.cancel("Cedar", today, "ann")

# --- tests/integration/test_storage.py ---
import pytest

from booking import Calendar

pytestmark = pytest.mark.integration


def test_save_and_load_round_trip(make_calendar, today, tmp_path):
    path = tmp_path / "bookings.json"
    cal = make_calendar(bookings=[("Ash", today, "ann"), ("Cedar", today, "bob")])
    cal.save(path)
    assert Calendar.load(cal.rooms, path).bookings == cal.bookings


def test_empty_calendar_round_trip(make_calendar, tmp_path):
    path = tmp_path / "bookings.json"
    make_calendar().save(path)
    assert Calendar.load(["Ash"], path).bookings == {}
