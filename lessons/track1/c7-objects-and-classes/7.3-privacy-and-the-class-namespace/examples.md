# Examples for 7.3

## Worked example: Hidden names and shared names

Inside the class, self.__combination works. Outside, Python has renamed it to _Safe__combination, so the plain name fails, and Python even suggests the mangled name. This discourages accidental use but does not truly lock anything: privacy in Python is a convention. opened belongs to the class, so every Safe shares it.

## Example 1: Shared counters and per-object data

`count` is stored once on the class, so every member sees 2. Assigning `b.club` did not change the class: it gave `b` its own attribute that hides the shared one. `vars()` shows exactly which attributes live on each instance.

## Example 2: One underscore, two underscores

The single underscore is only a convention, so `t._target` works (but you are on your own if it changes). The double underscore name raises an AttributeError under its own name because it was mangled; it is still there under `_Thermostat__calibration`.
