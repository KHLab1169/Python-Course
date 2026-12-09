# Properties and encapsulation

@property, setters, naming conventions for privacy, @classmethod and @staticmethod.

## Idea

In Python, attributes are public by default, and that is fine: start with plain attributes. If you later need to validate or compute a value, **`@property`** turns a method into something accessed like an attribute, so `user.email` can run checking code on assignment without changing any calling code. That is why Python does not need Java-style `get_x()`/`set_x()` methods.

A property has a getter (the decorated method) and optionally a **setter** (`@email.setter`) that validates new values; with no setter it is **read-only**. Computed properties (`area` from width and height) never go stale, because they are calculated on access.

Privacy is a **convention**: a single leading underscore (`_balance`) means "internal, don't touch from outside", and tools and readers respect it. A double underscore (`__secret`) triggers **name mangling** to `_ClassName__secret`, which mainly prevents accidental clashes in subclasses; it is not security. Two other decorators change what a method receives: `@classmethod` gets the class (`cls`) and is the standard way to write **alternative constructors** like `Date.from_string(...)`; `@staticmethod` gets neither and is just a function that lives in the class namespace.

## How

- `@property def x(self): return self._x`; `@x.setter def x(self, value): ...validate...; self._x = value`.
- Read-only: a property with no setter. Computed: return a calculation.
- `_name` means internal; `__name` mangles to `_Class__name`.
- `@classmethod def from_json(cls, text): return cls(...)` for alternative constructors (works for subclasses too).
- `@staticmethod` for helpers that need neither instance nor class.
- Start with plain attributes; switch to a property when you need logic.

## Common mistakes

**Writing getters and setters for every attribute.** Use plain attributes and add properties only when needed.

**Storing the value under the property's own name.** `self.width = value` inside the setter calls itself forever. Use `self._width`.

**Treating `__name` as security.** It is only renamed; anyone can still reach it.

## Key points

- Start with public attributes; use `@property` to add logic without changing callers.
- Setters validate; properties without setters are read-only; computed properties never go stale.
- `_name` is a convention; `__name` is mangled, not private.
- `@classmethod` for alternative constructors; `@staticmethod` for plain helpers.
