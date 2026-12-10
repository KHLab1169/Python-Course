# Making your own classes

class, creating instances, attributes, methods and what self means.

## Idea

A **class** is a blueprint for making objects. It describes what data each object holds and what it can do. Each object made from the class is an **instance**. `class Lamp:` defines the blueprint; `kitchen = Lamp("kitchen")` builds one lamp, and `hall = Lamp("hall")` builds another. They share the same methods but each has its own data: one can be on while the other is off.

Data stored on an object is called an **attribute** (`kitchen.on`). Functions defined inside the class are **methods**. Every method receives the object it was called on as its first parameter, called **self** by convention. When you write `kitchen.switch()`, Python actually calls `Lamp.switch(kitchen)`, so inside the method `self` is the kitchen lamp. That is how one method can work with whichever object it was called on.

The special method `__init__` runs automatically when a new object is created. Its job is to give the object its starting attributes: `self.room = room`. The arguments you pass to the class, `Lamp("kitchen")`, are handed to `__init__`.

## How

- `class Name:` with a capitalised name, then indented methods.
- `obj = Name(args)` creates an instance and calls `__init__(self, args)`.
- In methods, `self.attr = value` stores data on that object; `self.attr` reads it.
- Call methods on an object: `obj.method(args)`; Python passes `obj` as `self`.
- Each instance has its own attributes; all instances share the class's methods.
- `__repr__` (chapter 9) controls how the object looks when printed or echoed.

## Common mistakes

**Forgetting `self` in the parameter list.** `def area():` makes `r.area()` raise a TypeError ("takes 0 positional arguments but 1 was given").

**Forgetting `self.` when using an attribute.** Inside a method, plain `width` is an unknown local name; write `self.width`.

**Misspelling `__init__`.** `__int__` or `_init_` is just another method, so attributes are never set. It needs two underscores on each side.

**Calling the method on the class without an object.** `Account.deposit(50)` treats 50 as `self`. Call it on an instance: `ada.deposit(50)`.

## Key points

- A class is a blueprint; each instance has its own attributes and shares the methods.
- `__init__` sets up a new object's attributes.
- `self` is the object a method was called on; use `self.attr` for its data.
- `obj.method(x)` is shorthand for `Class.method(obj, x)`.
