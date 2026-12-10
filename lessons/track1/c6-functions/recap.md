# Recap: Functions

## Summary

- def creates a function; return hands a value back, and a function without return gives None.
- A docstring right under def documents the function, and help() shows it.
- Rebinding a parameter never affects the caller, but changing a mutable object such as a list does.
- Keyword arguments and default values make calls clearer and parameters optional.
- *args and **kwargs collect extra arguments, and * and ** spread a list or dictionary into a call.
- Names assigned in a function are local; closures and nonlocal let inner functions remember outer values.
- Recursion solves a problem by calling the function on a smaller version of it, always with a base case.

## Functions

| Call | What it does |
| --- | --- |
| def name(params): | Creates a function. |
| return value | Ends the function and sends value back to the caller. |
| """docstring""" | Documents a function; read it with help() or __doc__. |
| help(obj) | Shows the documentation for a function, module or object. |
| callable(obj) | True if obj can be called like a function. |
| param=default | Gives a parameter a default value. |
| *args, **kwargs | Collect extra positional and keyword arguments. |
| f(*seq), f(**mapping) | Spread a sequence or dictionary into separate arguments. |
| global name | Lets a function assign to a global name (use sparingly). |
| nonlocal name | Lets an inner function assign to a name in the function around it. |
| lambda params: expression | Makes a small unnamed function. |
| map(func, seq) | Applies func to every item. |
| filter(func, seq) | Keeps the items for which func returns true. |
| sum(seq) | Adds up the numbers in a sequence. |

## Next

Chapter 7 moves from functions to objects, bundling data and the functions that work on it into classes of your own.
