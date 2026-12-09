# Recap: Magic methods, properties and iterators

## Summary

- Special methods, the ones with double underscores, let your classes work with Python's built-in syntax.
- __init__ sets up a new object; a subclass calls its parent's version with super().__init__().
- __len__, __getitem__, __setitem__ and __delitem__ make objects behave like sequences or mappings; you can also subclass list and dict.
- property turns methods into attribute-style access; staticmethod and classmethod attach helpers and alternative constructors to a class.
- Iterators produce values one at a time with __iter__ and __next__; generators do the same with far less code by using yield.
- Recursive generators, as in the eight queens puzzle, explore possibilities step by step and stop when they find what you need.

## Functions

| Call | What it does |
| --- | --- |
| __init__(self, ...) | Sets up a newly created object. |
| super() | Gives access to the parent class's version of a method. |
| __repr__(self) | Returns the text Python uses to show an object. |
| __len__(self) | Called by len(object). |
| __getitem__(self, key) | Called by object[key]. |
| __setitem__(self, key, value) | Called by object[key] = value. |
| __delitem__(self, key) | Called by del object[key]. |
| property / @property | Turns methods into an attribute with a getter and an optional setter. |
| @staticmethod | A function stored in a class that receives neither self nor cls. |
| @classmethod | A method that receives the class (cls) instead of an instance. |
| __iter__(self), __next__(self) | The iterator protocol used by for loops. |
| iter(object), next(iterator) | Get an iterator from an object; get its next value. |
| StopIteration | Raised by an iterator to say it has no more values. |
| yield, yield from | Produce a value from a generator; pass on every value from another generator. |
| generator.send(value) | Resumes a generator and passes a value in. |

## Next

Chapter 10 opens Python's standard library, the batteries included with every installation, and shows how to organise your own code into modules.
