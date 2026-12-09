# Practice: A temperature with properties

Write a class Temperature with checked and computed attributes.

Specification:
- Temperature(celsius) stores the temperature.
- celsius is a property; setting it below -273.15 raises ValueError (also in __init__).
- fahrenheit is a property computed from celsius (celsius * 9 / 5 + 32); setting it updates celsius.
- Temperature.from_fahrenheit(f) is a classmethod that creates a Temperature.

Examples:
- Temperature(100).fahrenheit is 212.0
- t = Temperature(0); t.fahrenheit = 212 makes t.celsius 100.0
- Temperature.from_fahrenheit(32).celsius is 0.0

Edge cases: Temperature(-300) raises ValueError; -273.15 itself is allowed.

## Hints

- In __init__, assign self.celsius = celsius so the setter's check runs there too.
- Store the real value in self._celsius and expose it through @property.
- The fahrenheit setter can simply set self.celsius, reusing the check.

## Explanation

Properties let callers use plain attribute syntax while the class keeps control: the setter validates every change, including the one in __init__, and fahrenheit is always computed, so it can never go out of date.
