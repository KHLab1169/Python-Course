import re
from dataclasses import dataclass

ORDER = re.compile(r"(\w+) x(\d+)")
lines = ["tea x2", "nonsense", "cake x10"]
parsed = [(m[1], int(m[2])) for line in lines if (m := ORDER.fullmatch(line))]
print(parsed)

defaults = {"size": "M", "milk": True, "sugar": 0}
print({**defaults, "sugar": 2, "extra": "cinnamon"})

@dataclass
class Point:
    x: int
    y: int

def describe(event):
    match event:
        case {"type": "click", "at": Point(x=0, y=y)}:
            return f"click on the left edge at height {y}"
        case {"type": "click", "at": Point(x=x, y=y)} if x == y:
            return f"click on the diagonal at {x}"
        case {"type": "keys", "keys": [first, *rest]}:
            return f"{first!r} pressed, then {len(rest)} more"
        case {"type": kind}:
            return f"unhandled {kind}"

for e in [{"type": "click", "at": Point(0, 7)}, {"type": "click", "at": Point(4, 4)},
          {"type": "keys", "keys": ["a", "b", "c"]}, {"type": "scroll", "dy": 3}]:
    print(describe(e))