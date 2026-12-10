from datetime import date

class Event:
    def __init__(self, title, day):
        self.title, self.day = title, day
        self.__token = "internal"

    @classmethod
    def from_string(cls, text):
        title, _, iso = text.partition("@")
        return cls(title.strip(), date.fromisoformat(iso.strip()))

    @staticmethod
    def is_weekend(day):
        return day.weekday() >= 5

    def __repr__(self):
        return f"{type(self).__name__}({self.title!r}, {self.day})"

class Meetup(Event):
    pass

e = Event.from_string("Python night @ 2026-11-21")
m = Meetup.from_string("Rust club @ 2026-11-24")
print(e, m, Event.is_weekend(e.day), Event.is_weekend(m.day))
print([name for name in vars(e) if "token" in name])