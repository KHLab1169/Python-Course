# Recap: Objects and classes

## Summary

- Objects bundle data (attributes) and behaviour (methods); strings, lists and dictionaries are objects too.
- Polymorphism means code can work with any object that supports the operations it uses.
- A class is a blueprint, and self is the particular object a method was called on.
- Privacy is a convention: one underscore means internal, two underscores trigger name mangling.
- Subclasses inherit from a superclass and can override or add methods; isinstance, issubclass, hasattr and getattr inspect objects while a program runs.
- Abstract base classes define methods every subclass must provide.

## Functions

| Call | What it does |
| --- | --- |
| class Name(Base): | Defines a new class, optionally based on another class. |
| self | The first parameter of every method: the object the method was called on. |
| __init__(self, ...) | Runs automatically when an object is created, to set up its attributes. |
| dir(object) | Lists the names (attributes and methods) an object has. |
| type(object) | Returns the class of an object. |
| isinstance(object, class) | Checks whether an object is an instance of a class or one of its subclasses. |
| issubclass(A, B) | Checks whether class A is a subclass of class B. |
| hasattr(object, name) | Checks whether an object has an attribute with the given name. |
| getattr(object, name, default) | Gets an attribute by name, returning default if it is missing. |
| Class.__bases__ | The tuple of classes a class directly inherits from. |
| abc.ABC | Base class for abstract classes. |
| @abc.abstractmethod | Marks a method that every subclass must implement. |

## Next

Chapter 8 covers exceptions, so your programs and classes can report problems clearly and recover from them instead of crashing.
