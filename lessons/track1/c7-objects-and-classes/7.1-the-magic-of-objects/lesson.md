# The magic of objects

Polymorphism, encapsulation and inheritance explained with everyday examples, and why you already use objects.

## Idea

An **object** bundles some data together with the operations that make sense for that data. You have been using objects all along: a string holds characters and knows how to `upper()` itself; a list holds items and knows how to `append`. Object-oriented programming is about designing your own kinds of objects in the same spirit. Three ideas sit at its heart.

**Polymorphism** ("many shapes") means different kinds of objects can respond to the same operation in their own way. `len` works on strings, lists and dictionaries; `+` adds numbers but joins strings. Code that only relies on "this thing supports `len`" works with all of them, without checking types. Python people call this **duck typing**: if it walks like a duck and quacks like a duck, treat it as a duck.

**Encapsulation** means hiding the details of how an object works behind a small set of methods. You call `list.sort()` without knowing which sorting algorithm runs. **Inheritance** lets a new kind of object start from an existing one and change only what differs. Together these let large programs be built from parts that each make sense on their own.

## How

- An object = data (attributes) + behaviour (methods). `type(x)` tells you what kind of object `x` is.
- Polymorphism: the same call works on different types, each doing the right thing.
- Duck typing: rely on what an object can do (its methods), not on what type it is.
- Encapsulation: use an object through its methods; do not depend on its insides.
- Inheritance: a new class reuses an existing class and overrides only what differs (lesson 7.4).
- `dir(x)` lists what an object can do; `help(x)` explains it.

## Common mistakes

**Checking types everywhere.** `if type(x) == list:` rejects tuples and other sequences that would work fine. Rely on behaviour, and check with `isinstance` only when you must.

**Thinking objects are only for big programs.** Every value in Python is already an object; classes are just a way to make your own.

**Reaching into an object's internals.** Use its methods; internals can change, the methods are the promise.

## Key points

- Every Python value is an object with data and methods.
- Polymorphism: one operation, many types, each doing the right thing.
- Duck typing: depend on what an object can do, not its exact type.
- Encapsulation hides details behind methods; inheritance reuses and extends classes.
