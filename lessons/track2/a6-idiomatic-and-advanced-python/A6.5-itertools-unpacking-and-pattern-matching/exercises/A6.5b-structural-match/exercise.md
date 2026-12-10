# Structural match

Parse ('move', x, y) tuples and {'type': 'click', 'pos': (x, y)} dicts with match and guards.

## Hints

- A case pattern can be a tuple like ('move', x, y) that also binds the names.
- Mapping patterns look like {'type': 'click', 'pos': (x, y)} and match dicts that contain those keys.
- Add a guard with if after the pattern, for example to reject negative coordinates.

## Explanation

Cases are tried top to bottom, so the more specific right-click pattern must come before the general click. Mapping patterns ignore extra keys. Class patterns like int(x) check the type and bind in one step, and guards add conditions that patterns cannot express.
