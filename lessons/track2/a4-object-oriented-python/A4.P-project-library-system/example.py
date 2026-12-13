from dataclasses import dataclass, field


@dataclass
class Seat:
    number: str
    taken_by: str | None = None


@dataclass
class Flight:
    code: str
    seats: dict[str, Seat] = field(default_factory=dict)

    def book(self, number, passenger):
        seat = self.seats[number]
        if seat.taken_by:
            raise ValueError(f"{number} is already taken")
        seat.taken_by = passenger

    def free(self):
        return [s.number for s in self.seats.values() if s.taken_by is None]


f = Flight("AC870", {n: Seat(n) for n in ["1A", "1B", "2A"]})
f.book("1A", "Noor")
print(f.free())
print(f.seats["1A"])