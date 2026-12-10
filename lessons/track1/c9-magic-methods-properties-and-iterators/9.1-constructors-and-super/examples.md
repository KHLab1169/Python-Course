# Examples for 9.1

## Worked example: A subclass that builds on its parent's setup

When a subclass defines its own __init__, the parent's __init__ no longer runs by itself. super().__init__(...) calls it explicitly, so label and seconds still get set. super() works the same way inside any overridden method, such as describe.

## Example 1: Building on the parent's setup

`LoudTimer` reuses Timer's setup and its description, adding one detail to each. `BrokenTimer` replaced the constructor without calling the parent's, so `label` and `seconds` were never set and `describe` fails later with an AttributeError.

## Example 2: A useful __repr__ next to __init__

Without `__repr__`, printing the list would show unreadable text like `<__main__.Book object at 0x...>`. `type(self).__name__` gives the real class name, so the Ebook builds on the parent's text through `super()` and still shows its own name.
