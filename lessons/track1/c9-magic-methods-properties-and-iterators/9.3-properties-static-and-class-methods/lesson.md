# Properties, static and class methods

property for computed or checked attributes, @staticmethod and @classmethod, and a glance at __getattr__.

## Idea

Sometimes an attribute should be checked when it is set, or computed from other attributes when it is read. A **property** lets you do that while keeping the plain `obj.attr` syntax. You write a method decorated with `@property` for reading, and optionally a `@name.setter` method for assigning. To the outside world it still looks like an ordinary attribute.

That matters because it lets you start simple. Give a class a plain attribute today; if you later need validation or a computed value, turn it into a property and no code that uses the class has to change. That is why Python code rarely has `get_x()` and `set_x()` methods.

Two other decorators change what a method receives. A **staticmethod** gets no `self` at all: it is a plain function that lives in the class because it belongs with it logically. A **classmethod** receives the class itself (by convention `cls`) instead of an instance, which makes it ideal for **alternative constructors** such as `Date.from_string("2026-11-20")`. Because it uses `cls`, it also builds the right type when called on a subclass.

## How

- `@property` on a method `def x(self)` makes `obj.x` call it, with no brackets.
- `@x.setter` on `def x(self, value)` runs on `obj.x = value`; without a setter the property is read-only.
- Store the real value under another name, usually with an underscore: `self._x`.
- `@staticmethod`: no `self` or `cls`; call as `Class.helper(...)` or `obj.helper(...)`.
- `@classmethod`: first parameter is the class (`cls`); typical use is `return cls(...)` as an alternative constructor.
- `__getattr__(self, name)` runs only when normal lookup fails, which is handy for forwarding attributes.

## Common mistakes

**Storing the value under the property's own name.** `self.width = value` inside the width setter calls the setter again, forever (RecursionError). Store it as `self._width`.

**Calling a property with brackets.** `r.area()` fails because `r.area` is already the number. Write `r.area`.

**Writing getters and setters by habit.** Start with a plain attribute; switch to a property only when you need checking or computing.

**Using `@staticmethod` where you need the class.** If the method builds an object, use `@classmethod` so subclasses get the right type.

## Key points

- Properties look like attributes but run code when read or set.
- A setter validates values; a property without a setter is read-only.
- `@classmethod` receives the class and is ideal for alternative constructors.
- `@staticmethod` is a plain function grouped inside a class.
