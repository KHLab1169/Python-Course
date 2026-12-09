class Timer:
    def __init__(self, label, seconds=60):
        self.label = label
        self.seconds = seconds

    def describe(self):
        return f"{self.label}: {self.seconds} s"


class EggTimer(Timer):
    def __init__(self, label="Eggs"):
        super().__init__(label, seconds=300)   # let Timer do its setup first
        self.beeps = 3                         # then add what is new

    def describe(self):
        return super().describe() + f", beeps {self.beeps} times"


print(Timer("Tea").describe())
print(Timer("Pasta", 600).describe())
print(EggTimer().describe())