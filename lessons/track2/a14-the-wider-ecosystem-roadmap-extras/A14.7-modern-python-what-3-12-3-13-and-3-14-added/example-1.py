import copy, itertools, sys
from dataclasses import dataclass

@dataclass(frozen=True)
class Shift:
    who: str
    hours: int

s = Shift("Ada", 6)
longer = copy.replace(s, hours=8)               # 3.13: works on frozen dataclasses
print(s, "->", longer)

type Pair[T] = tuple[T, T]                       # 3.12: type statement with a generic
def swap[T](p: Pair[T]) -> Pair[T]:
    return (p[1], p[0])
print(swap(("in", "out")))

print(list(itertools.batched(["mon", "tue", "wed", "thu", "fri"], 2)))   # 3.12

for raw in ["8", "eight", None]:
    try:
        print(int(raw) * 2)
    except ValueError, TypeError:                # 3.14: no brackets needed
        print(f"could not double {raw!r}")
print("running on Python", f"{sys.version_info.major}.{sys.version_info.minor}")