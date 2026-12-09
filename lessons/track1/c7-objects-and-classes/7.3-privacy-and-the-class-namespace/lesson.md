# Privacy and the class namespace

Hiding attributes by convention with a leading underscore, name mangling with two underscores, and attributes shared by the whole class.

## Idea

Python takes a relaxed view of privacy: nothing is truly hidden, and programmers agree on conventions instead. A name starting with **one underscore**, like `_balance`, means "internal: please don't use this from outside". Python does not stop you, but it signals that the name may change without warning.

A name starting with **two underscores** inside a class, like `__secret`, triggers **name mangling**: Python renames it to `_ClassName__secret`. The purpose is not security (you can still reach it by its mangled name) but to stop a subclass from accidentally overwriting an attribute it did not know existed. Most code only ever needs the single underscore.

Attributes can live in two places. Assigned with `self.x = ...` inside a method, they belong to **one instance**. Assigned directly in the class body, they belong to **the class** and are shared by every instance. Class attributes suit values that are the same for all instances (a counter of how many were made, a default setting). When you read `obj.x`, Python looks on the instance first and then on the class.

## How

- `_name`: internal by convention. Still accessible, but treat it as private.
- `__name` inside a class becomes `_ClassName__name` (name mangling). It avoids clashes in subclasses.
- Names like `__init__` with underscores on **both** sides are special methods, not private ones.
- Class attribute: assigned in the class body, shared by all instances. Instance attribute: `self.x = ...`, one per object.
- Reading `obj.x` checks the instance, then the class. Assigning `obj.x = ...` always creates or changes an instance attribute.
- Change a class attribute through the class: `ClassName.x = ...`.

## Common mistakes

**Using a mutable class attribute for per-object data.** `items = []` in the class body is shared by all instances, so one object's append shows up in all. Create it in `__init__`: `self.items = []`.

**Expecting double underscores to be secure.** Mangling only renames. Do not keep secrets in attributes and assume they are hidden.

**Changing a class attribute through an instance.** `a.count += 1` creates an instance attribute on `a` and leaves the class's value alone. Use `Member.count += 1`.

## Key points

- `_name` means "internal" by agreement; Python does not enforce it.
- `__name` is mangled to `_Class__name` to avoid clashes with subclasses, not to keep secrets.
- Class attributes are shared; instance attributes belong to one object.
- Put per-object lists and dictionaries in `__init__`, never in the class body.
