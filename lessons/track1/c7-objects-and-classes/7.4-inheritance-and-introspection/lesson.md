# Inheritance and introspection

Subclasses, overriding methods, issubclass and isinstance, multiple superclasses, and hasattr and getattr.

## Idea

**Inheritance** lets you define a new class as a specialised version of an existing one. `class Car(Vehicle):` makes `Car` a **subclass** of `Vehicle` (its **superclass**). A Car automatically has everything a Vehicle has, and you only write what is different. That avoids copying code and keeps related classes consistent.

A subclass can **override** a method by defining one with the same name; Car's version then replaces Vehicle's for Car objects. Often you want to extend rather than replace, and `super()` lets the subclass call the superclass's version: `super().__init__(name)` runs the parent's setup before adding the child's own attributes.

**Introspection** means asking objects about themselves while the program runs. `isinstance(obj, Vehicle)` is true for Vehicles and for instances of any subclass, which makes it the right check (unlike comparing `type()`). `issubclass(Car, Vehicle)` asks about classes. `hasattr(obj, "name")` and `getattr(obj, "name", default)` check for and read an attribute whose name you only know as a string.

## How

- `class Child(Parent):` inherits every attribute and method of `Parent`.
- Define a method with the same name to override it; call `super().method(...)` to reuse the parent's version.
- In `__init__`, call `super().__init__(...)` so the parent's attributes are set up too.
- `isinstance(obj, Class)` includes subclasses; it accepts a tuple of classes.
- `issubclass(A, B)`, `hasattr(obj, "attr")`, `getattr(obj, "attr", default)`, `type(obj).__name__`.
- A class can inherit from several classes (`class C(A, B):`); Python searches them in a fixed order shown by `C.__mro__`.

## Common mistakes

**Forgetting `super().__init__()`.** The parent's attributes are never set, and its methods fail with an AttributeError.

**Using `type(x) == Parent`.** It is false for subclasses. Use `isinstance(x, Parent)`.

**Inheriting just to reuse one method.** If a Car is not really a kind of Engine, do not inherit. Give the Car an engine attribute instead (composition).

**Deep inheritance chains.** Five levels of subclasses are hard to follow. Keep hierarchies shallow.

## Key points

- `class Child(Parent):` inherits everything; override only what differs.
- `super()` calls the parent's version, especially in `__init__`.
- Use `isinstance` (it includes subclasses), `hasattr` and `getattr` to inspect objects.
- Prefer a shallow hierarchy, and composition when "is a kind of" does not fit.
