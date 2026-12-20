from dataclasses import FrozenInstanceError, dataclass


@dataclass(frozen=True)
class Reading:
    sensor: str
    celsius: float

    def __post_init__(self):
        if not self.sensor:
            raise ValueError("sensor: must not be empty")
        if not -90 <= self.celsius <= 60:
            raise ValueError(f"celsius: must be between -90 and 60, got {self.celsius}")


print(Reading("roof", 21.5))
for args in [("", 20.0), ("roof", 400.0)]:
    try:
        Reading(*args)
    except ValueError as error:
        print("refused:", error)
try:
    Reading("roof", 21.5).celsius = 999
except FrozenInstanceError:
    print("can't change a frozen reading")
