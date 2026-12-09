# Examples for A4.5

## Worked example: dataclass, frozen and Enum

The decorator writes __init__, __repr__ and __eq__ from the annotated fields. Frozen instances are hashable, so they can be dict keys, and replace() makes a modified copy instead of mutating.

## Example 1: Dataclass options in action

`order=True` sorts by the fields that take part in comparison (only `priority` here), and `__post_init__` rejected an invalid priority. The frozen Point refuses changes, `replace` makes a modified copy, and equal frozen points collapse in a set because they are hashable.

## Example 2: Enums and a Protocol

`StrEnum` members are real strings, which is why `Status.OPEN == "open"` is True and they serialise cleanly; `auto()` used the lower-case name. Looking up an unknown value fails loudly. Square satisfies the Shape protocol without inheriting from it, simply by having `area`; Label does not.
