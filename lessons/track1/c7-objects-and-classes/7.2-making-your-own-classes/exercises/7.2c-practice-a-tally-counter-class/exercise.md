# Practice: A tally counter class

Write a class Tally that counts things.

Specification:
- Tally() starts at 0; Tally(5) starts at 5.
- add(n=1) adds n and returns the new value. A negative n is refused: the value stays as it was, and add returns it unchanged.
- reset() sets the value back to 0.
- The current count is in the attribute value.

Examples:
- t = Tally(); t.add(); t.add(3) leaves t.value at 4
- Tally(5).add(2) returns 7

Edge cases: each Tally keeps its own value; add(0) is allowed.

## Hints

- Store the count on self in __init__: self.value = start.
- Check n before changing anything: only add when n >= 0, so a refused call leaves the value as it was. Return self.value either way.
- Methods change self.value; using the class name instead would share one value between all tallies.

## Explanation

Attributes set on self belong to each object, so two tallies count independently. Checking before changing state means a refused call leaves the object exactly as it was. Chapter 8 shows a stronger way to refuse: raising an error that the caller can't ignore.
