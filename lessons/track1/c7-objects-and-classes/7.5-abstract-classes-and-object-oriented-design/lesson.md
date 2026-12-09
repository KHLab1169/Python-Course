# Abstract classes and object-oriented design

Abstract base classes with the abc module, and simple rules for deciding which classes and methods a program needs.

## Idea

Sometimes a class exists only to define what its subclasses must be able to do. A `Shape` base class says "every shape has an area", but there is no sensible area for a plain Shape. An **abstract base class** (from the `abc` module) makes that explicit: methods marked `@abstractmethod` have no real implementation, and Python refuses to create an object of any class that has not filled them all in. Mistakes show up when an object is created, not later when a missing method is finally called.

The other half of this lesson is design: deciding which classes a program needs at all. A simple, reliable method is to write a short description of the problem and look at the words. **Nouns** suggest classes (Library, Book, Member, Loan); **verbs** suggest methods (borrow, return, reserve); **adjectives** often suggest attributes (overdue, available). Then check the result: each class should have one clear job, and each method should belong to the class whose data it uses most.

Do not force classes where a function will do. A program that converts a file from one format to another may be one function. Classes earn their place when data and behaviour belong together and there are several of something.

## How

- `from abc import ABC, abstractmethod`; subclass `ABC` and decorate required methods with `@abstractmethod`.
- Creating an instance of a class with unfilled abstract methods raises a TypeError.
- Subclasses must override every abstract method before they can be instantiated.
- Design: nouns become classes, verbs become methods, adjectives often become attributes.
- Give each class one responsibility; put each method where its data lives.
- Prefer plain functions when there is no state to keep.

## Common mistakes

**Making a class for every noun.** If something has no behaviour and one value, a string or number is enough.

**Putting methods in the wrong class.** If a method mostly uses another object's attributes, it probably belongs to that object.

**Forgetting to inherit from `ABC`.** `@abstractmethod` alone has no effect on a normal class; the class must subclass `ABC`.

**Using classes where a function will do.** A class with one method and no data is usually just a function.

## Key points

- Abstract base classes define methods that subclasses must provide; unfinished subclasses cannot be created.
- Shared behaviour can live in the base class alongside the abstract methods.
- Nouns suggest classes, verbs methods, adjectives attributes.
- One job per class; methods go where their data lives; functions are fine when there is no state.
