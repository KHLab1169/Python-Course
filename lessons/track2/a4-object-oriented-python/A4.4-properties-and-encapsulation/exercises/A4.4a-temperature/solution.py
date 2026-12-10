ABSOLUTE_ZERO = -273.15


class Celsius:
    def __init__(self, celsius=0.0):
        self.celsius = celsius           # validated by the setter

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < ABSOLUTE_ZERO:
            raise ValueError(f"{value} C is below absolute zero")
        self._celsius = float(value)

    @property
    def fahrenheit(self):
        return self._celsius * 9 / 5 + 32

    def __repr__(self):
        return f"Celsius({self._celsius})"


if __name__ == "__main__":
    t = Celsius(21.5)
    print(t, t.fahrenheit)
    t.celsius = -40
    print(t, t.fahrenheit)
    assert t.fahrenheit == -40
    for bad in (lambda: Celsius(-300), lambda: setattr(t, "fahrenheit", 100)):
        try:
            bad()
        except (ValueError, AttributeError) as e:
            print(type(e).__name__ + ":", e)