# Refactor: Tidy an inventory class

This class works and its tests pass. Make it read the way an experienced Python developer would write it, without changing how it behaves.

Clean up:
- add: use get() with a default instead of the if/else.
- has: return the condition itself.
- report: a comprehension over items(), with f-strings.

The tests check the behaviour stays the same, and a last check reads your code for those patterns.

## Hints

- self.items[name] = self.items.get(name, 0) + qty works whether or not the name is there yet.
- has can be one line: return self.items.get(name, 0) > 0.
- report: [f"{name} x{qty}" for name, qty in self.items.items()].

## Explanation

Every method shrinks to the one idea it carries. Returning the comparison itself means there is no True/False branch to get backwards, and items() gives the name and quantity together without a second lookup.
