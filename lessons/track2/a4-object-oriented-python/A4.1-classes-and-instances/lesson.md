# Classes and instances

__init__, attributes, methods, custom exceptions, and class vs instance data.

## Idea

A **class** bundles data and the functions that work on it into a new type. Each **instance** created from it has its own data in **instance attributes** (usually set in `__init__` through `self`), and shares the class's **methods**. `self` is simply the instance the method was called on: `cart.add(item)` is `Cart.add(cart, item)`.

Attributes defined in the class body, outside any method, are **class attributes**, shared by every instance. They suit constants and defaults (`max_items = 50`). The trap: a **mutable** class attribute such as a list is shared too, so appending through one instance changes it for all of them. Per-instance containers belong in `__init__`.

Good classes keep their data **valid**. The constructor checks its arguments, and methods that change state enforce the rules (a balance cannot go negative), raising clear, preferably custom, exceptions. That way, once an object exists, the rest of the program can trust it, instead of every caller re-checking. Python also lets you look attributes up dynamically (`getattr`) and inspect an instance's own data in `vars(obj)`, which shows the line between instance and class data clearly.

## How

- `class Cart:` with `def __init__(self, owner):` setting `self.owner = owner`.
- Methods take `self` first; call them as `obj.method(...)`.
- Class attributes for shared constants; instance attributes (in `__init__`) for per-object data.
- Never use a mutable class attribute for per-instance data.
- Validate in `__init__` and in mutating methods; raise custom exceptions.
- `vars(obj)` shows instance attributes; `type(obj).attr` reads class attributes.

## Common mistakes

**Mutable class attributes for per-object data.** Every instance shares them. Create them in `__init__`.

**Forgetting `self`.** A method without it fails when called, and an assignment without `self.` creates a local variable.

**Objects that can exist in invalid states.** Validate in the constructor and the methods that change data.

## Key points

- A class defines a type; instances hold their own data via `self`.
- Class attributes are shared; instance attributes belong to one object.
- Never use mutable class attributes for per-instance state.
- Validate in `__init__` and mutating methods so objects stay trustworthy.
