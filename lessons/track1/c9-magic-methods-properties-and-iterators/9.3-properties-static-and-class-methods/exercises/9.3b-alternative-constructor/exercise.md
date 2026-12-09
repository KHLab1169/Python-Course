# Alternative constructor

Add a classmethod from_string('3x4') to Rectangle and a staticmethod that checks whether a number is positive.

## Hints

- A classmethod receives the class as its first parameter (call it cls) and can return cls(...) to build a new object.
- In from_string, split '3x4' on 'x' and convert both parts to numbers.
- A staticmethod is a plain function kept inside the class; it gets no self or cls. Use it in __init__ to check both sides.

## Explanation

A classmethod is an alternative constructor: it receives the class itself, so a subclass calling from_string gets an object of the subclass. A staticmethod is just a helper that belongs with the class but needs neither self nor cls. A common mistake is writing Rectangle(...) inside from_string instead of cls(...), which breaks subclasses.
