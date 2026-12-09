# Inheritance and composition

super(), method resolution order, abstract bases, and favouring composition.

## Idea

**Inheritance** lets a class reuse and specialise another: `class EmailNotifier(Notifier)` gets all of Notifier's methods and can **override** some of them. Inside an override, `super().method(...)` calls the parent's version, so you extend behaviour instead of copying it. With multiple inheritance, Python follows the **method resolution order** (MRO), a single, predictable list of classes shown by `Class.__mro__`; `super()` means "the next class in the MRO", not simply "my parent".

An **abstract base class** (from `abc`) defines methods that subclasses **must** implement: decorating a method with `@abstractmethod` makes the base class impossible to instantiate and gives a clear error if a subclass forgets one. It documents and enforces an interface.

Inheritance is powerful but couples classes tightly: a change in the parent ripples into every child, and deep hierarchies become hard to follow. **Composition**, where an object holds other objects and delegates work to them, is often more flexible: a `Report` that has an exporter can switch from PDF to CSV at runtime, while a `PdfReport` subclass is stuck. A good test: inheritance for genuine "is a" relationships with shared behaviour, composition for "has a" or "uses a".

## How

- `class Child(Parent):`; override methods; call `super().__init__(...)` in the child's `__init__`.
- `Class.__mro__` shows the lookup order; `isinstance(obj, Parent)` respects inheritance.
- `from abc import ABC, abstractmethod`; subclasses must implement every abstract method.
- Prefer composition: pass collaborators into `__init__` and call their methods.
- Keep hierarchies shallow, one or two levels.

## Common mistakes

**Forgetting `super().__init__()`.** The parent's attributes are never set. Call it in the child's `__init__`.

**Deep inheritance trees for code reuse.** They become fragile. Prefer composition.

**Assuming `super()` means "my parent".** With multiple inheritance it follows the MRO.

## Key points

- Inheritance specialises a class; `super()` extends the parent's behaviour.
- The MRO decides method lookup; inspect it with `__mro__`.
- Abstract base classes enforce required methods.
- Prefer composition for flexibility; inherit for real "is a" relationships.
