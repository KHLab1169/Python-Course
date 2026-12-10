class Timer:
    def __init__(self, label, seconds=60):
        self.label = label
        self.seconds = seconds

    def describe(self):
        return f"{self.label}: {self.seconds} s"

class LoudTimer(Timer):
    def __init__(self, label, seconds=60, volume=5):
        super().__init__(label, seconds)   # Timer sets label and seconds
        self.volume = volume               # then add our own attribute

    def describe(self):
        return super().describe() + f" (volume {self.volume})"

class BrokenTimer(Timer):
    def __init__(self, label, volume):
        self.volume = volume               # forgot super().__init__

print(LoudTimer("eggs", 300, volume=9).describe())
try:
    print(BrokenTimer("tea", 3).describe())
except AttributeError as error:
    print("AttributeError:", error)