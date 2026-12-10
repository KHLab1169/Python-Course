# Practice: Sizes of anything

Write sizes(things) that returns a list of strings describing each object's type name and length.

Specification:
- For each object produce "typename: length" (for example "list: 3").
- Use type(obj).__name__ for the type name.
- Every object you are given has a length.

Examples:
- sizes(["abc", [1, 2], {"a": 1}]) returns ["str: 3", "list: 2", "dict: 1"]
- sizes(["", (1, 2, 3)]) returns ["str: 0", "tuple: 3"]

Edge cases: objects of other types that have a length, such as range(4) or a class written by someone else, work too, without any change to your code.

## Hints

- len() works on anything that has a length: strings, lists, dictionaries, tuples, ranges, and objects of other classes too.
- type(thing).__name__ gives the type's name, such as str, list or Box.
- Build each string with an f-string, f"{name}: {len(thing)}", and append it to a result list.

## Explanation

The function never checks what type it was given: it just asks for len(). That is polymorphism (and duck typing): it matters what an object can do, not what it is, so types written later work too. Chapter 8 shows how to cope with objects that have no length at all.
