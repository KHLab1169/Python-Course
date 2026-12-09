# Constructors and super()

__init__ in depth, overriding methods in subclasses, and calling the parent's version with super().

## Idea

A **constructor** is the code that runs when a new object is made. In Python that is `__init__`: `Timer("tea", 180)` creates an empty object and immediately calls `__init__` on it with those arguments. Its job is to put the object in a valid starting state, so every method can rely on the attributes being there.

When a subclass defines its own `__init__`, it **replaces** the parent's. Python does not run both automatically. If the parent sets up attributes the subclass still needs, the subclass must call the parent's constructor itself, and **super()** is how: `super().__init__(label, seconds)` runs the parent's version on the same object. Forgetting it is the most common inheritance bug, and it shows up later as an AttributeError far from the real cause.

`super()` works for any method, not just constructors. It means "the next class up in the inheritance chain", which keeps working even if you later insert a class in between or use multiple inheritance. Always prefer it over naming the parent class directly (`Timer.__init__(self, ...)`).

## How

- `__init__(self, ...)` runs automatically on every new instance; it should set every attribute the methods use.
- A subclass's `__init__` replaces the parent's; call `super().__init__(...)` to run the parent's setup too.
- Usually call `super().__init__` first, then add the subclass's own attributes.
- `super().method(...)` calls the parent's version of any method, so you extend rather than copy.
- `__init__` must return `None`; it sets up an object, it does not produce one.
- `__repr__` (a code-like description for developers, like `Timer('tea', 60)`) is often written alongside `__init__`.

## Common mistakes

**Forgetting `super().__init__()` in a subclass.** Parent attributes are missing and methods fail with an AttributeError.

**Calling the parent by name.** `Book.__init__(self, ...)` works until the hierarchy changes. Use `super().__init__(...)`.

**Doing heavy work in `__init__`.** Reading files or connecting to servers there makes objects slow and hard to test. Keep it to setting attributes; add a separate method or a classmethod for loading.

## Key points

- `__init__` puts each new object into a valid starting state.
- A subclass's `__init__` replaces the parent's; call `super().__init__(...)` to keep the parent's setup.
- `super().method()` extends a parent's method instead of copying it.
- Add a `__repr__` so objects print readably.
