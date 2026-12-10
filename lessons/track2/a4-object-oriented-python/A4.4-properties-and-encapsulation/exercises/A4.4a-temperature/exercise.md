# Temperature

A Celsius class with a validated temperature property and a read-only fahrenheit property.

## Hints

- Store the value in self._celsius and expose it with @property def celsius.
- Add @celsius.setter that raises ValueError below absolute zero, -273.15, and assign through the property in __init__ so the check also runs on creation.
- fahrenheit is a property with no setter that returns celsius * 9 / 5 + 32.

## Explanation

Assigning self.celsius in __init__, rather than self._celsius, sends the starting value through the same validation as later changes, so an invalid object can never exist. fahrenheit is derived on demand, so the two scales can never drift out of sync. Properties let you start with a plain attribute and add checks later without changing any calling code.
