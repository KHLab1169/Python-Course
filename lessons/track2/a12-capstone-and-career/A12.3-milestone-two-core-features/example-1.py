def minutes(t):
    h, m = map(int, t.split(":"))
    return h * 60 + m

class ShiftBoard:
    def __init__(self):
        self.shifts = []

    def add(self, employee, day, start, end):
        if minutes(end) <= minutes(start):
            return 400, "A shift must end after it starts."
        for s in self.shifts:
            if s[:2] == (employee, day) and minutes(start) < minutes(s[3]) and minutes(s[2]) < minutes(end):
                return 409, f"{employee} already works then."
        self.shifts.append((employee, day, start, end))
        return 201, "saved"

# The done criteria from the spec, written as acceptance checks before the code:
criteria = [
    ("first shift is saved", ("Ana", "Fri", "09:00", "17:00"), (201, "saved")),
    ("overlap is refused", ("Ana", "Fri", "16:00", "20:00"), (409, "Ana already works then.")),
    ("back-to-back is fine", ("Ana", "Fri", "17:00", "20:00"), (201, "saved")),
    ("other people may overlap", ("Ben", "Fri", "16:00", "20:00"), (201, "saved")),
    ("end before start is refused", ("Cy", "Sat", "12:00", "09:00"), (400, "A shift must end after it starts.")),
]
board = ShiftBoard()
for name, args, expected in criteria:
    got = board.add(*args)
    print(f"{'PASS' if got == expected else 'FAIL'}  {name}: {got}")
print("saved shifts:", len(board.shifts))