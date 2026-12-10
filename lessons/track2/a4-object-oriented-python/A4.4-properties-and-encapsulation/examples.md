# Examples for A4.4

## Worked example: A validated property and a read-only one

Callers still write u.email as if it were a plain attribute, but every assignment is cleaned and checked. The leading underscore in _email is a convention that says 'internal, use the property'.

## Example 1: Validated, read-only and computed properties

Callers use plain attribute syntax while the setter validates, even in `__init__`. `area` is recalculated on every access so it never goes stale, and with no setter, assigning to it is refused with an AttributeError.

## Example 2: classmethod constructors, staticmethods and name mangling

`from_string` receives the class it was called on, so `Meetup.from_string` builds a Meetup without any extra code. The static method needs no instance at all. The double-underscore attribute was stored as `_Event__token`: renamed, not hidden.
