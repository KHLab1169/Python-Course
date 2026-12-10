class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    @classmethod
    def from_fahrenheit(cls, f):
        return cls(round((f - 32) * 5 / 9, 1))

    @classmethod
    def from_text(cls, text):              # "21.5C" or "70F"
        value, unit = float(text[:-1]), text[-1].upper()
        return cls(value) if unit == "C" else cls.from_fahrenheit(value)

    @staticmethod
    def is_freezing(celsius):
        return celsius <= 0

    def __repr__(self):
        return f"{type(self).__name__}({self.celsius})"

class LabTemperature(Temperature):
    pass

print(Temperature.from_fahrenheit(212), Temperature.from_text("21.5c"))
print(LabTemperature.from_text("32F"))
print(Temperature.is_freezing(-3), Temperature.is_freezing(4))