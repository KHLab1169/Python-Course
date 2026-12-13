# Writes the booking library and its inherited test suite, runs it and prints the report.
# On your computer, save booking.py and test_booking.py and run: pytest -q
import contextlib, io, re
import pytest
from pathlib import Path

Path("booking.py").write_text('''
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
''')
Path("test_booking.py").write_text('''
from datetime import date, timedelta
import pytest
from booking import Calendar, BookingError

cal = Calendar(["Ash", "Birch", "Cedar"])
tomorrow = date.today() + timedelta(days=1)

def test_book():
    cal.book("Ash", tomorrow, "ann")
    assert cal.bookings[("Ash", tomorrow)] == "ann"

def test_free_rooms():
    assert cal.free_rooms(tomorrow) == ["Birch", "Cedar"]

def test_book_taken():
    with pytest.raises(BookingError):
        cal.book("Ash", tomorrow, "bob")

def test_book_unknown_room():
    c = Calendar(["Ash", "Birch", "Cedar"])
    with pytest.raises(BookingError):
        c.book("Oak", tomorrow, "ann")

def test_book_unknown_room_2():
    c = Calendar(["Ash", "Birch", "Cedar"])
    with pytest.raises(BookingError):
        c.book("", tomorrow, "ann")

def test_book_past():
    c = Calendar(["Ash", "Birch", "Cedar"])
    with pytest.raises(BookingError):
        c.book("Ash", date.today() - timedelta(days=1), "ann")

def test_book_today():
    c = Calendar(["Ash", "Birch", "Cedar"])
    c.book("Birch", date.today(), "ann")
    assert c.free_rooms(date.today()) == ["Ash", "Cedar"]

def test_cancel():
    cal.cancel("Ash", tomorrow, "ann")
    assert cal.free_rooms(tomorrow) == ["Ash", "Birch", "Cedar"]

def test_cancel_not_yours():
    c = Calendar(["Ash", "Birch", "Cedar"])
    c.book("Cedar", tomorrow, "ann")
    with pytest.raises(BookingError):
        c.cancel("Cedar", tomorrow, "bob")

def test_cancel_nothing():
    c = Calendar(["Ash", "Birch", "Cedar"])
    with pytest.raises(BookingError):
        c.cancel("Cedar", tomorrow, "ann")

def test_save():
    c = Calendar(["Ash", "Birch", "Cedar"])
    c.book("Ash", tomorrow, "ann")
    c.save("bookings.json")

def test_load():
    c = Calendar.load(["Ash", "Birch", "Cedar"], "bookings.json")
    assert c.bookings == {("Ash", tomorrow): "ann"}
''')
out = io.StringIO()
with contextlib.redirect_stdout(out):
    code = pytest.main(["-q", "-p", "no:cacheprovider", "test_booking.py"])
print(re.sub(r" in [\d.]+s", "", out.getvalue()).strip())
print("exit code:", code)
