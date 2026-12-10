class Thermostat:
    def __init__(self, celsius=20):
        self.celsius = celsius          # goes through the setter below

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if not 5 <= value <= 30:
            raise ValueError(f"{value} is outside the safe range 5-30")
        self._celsius = value

    @property
    def fahrenheit(self):               # computed every time it is read
        return self._celsius * 9 / 5 + 32


t = Thermostat()
t.celsius = 22
print(t.celsius, t.fahrenheit)
try:
    t.celsius = 90
except ValueError as err:
    print("Refused:", err)