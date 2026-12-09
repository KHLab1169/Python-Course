# Examples for 9.3

## Worked example: A thermostat that checks its setting

To the outside world celsius and fahrenheit look like plain attributes, but reading or setting them runs methods. That lets you check values and compute results without changing how other code uses the class.

## Example 1: Computed and checked attributes

`area` has no storage of its own, so it is always up to date. The width setter even runs from `__init__`, so a bad width is refused at creation too. `area` has no setter, so assigning to it raises an AttributeError.

## Example 2: Alternative constructors and helpers

Each classmethod builds a new object through `cls`, so calling it on `LabTemperature` produces a LabTemperature. `is_freezing` needs no object at all, so it is a staticmethod.
