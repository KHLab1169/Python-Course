# Raising exceptions

What an exception is, the raise statement, the most common built-in exceptions, and making your own exception class.

## Idea

An **exception** is Python's way of saying "something went wrong and I cannot carry on normally". When it happens, Python stops what it is doing and **raises** the exception, which travels up through the program until something handles it. If nothing does, the program stops and prints a traceback ending with the exception's type and message, like `ValueError: invalid literal for int() with base 10: 'abc'`.

The type tells you the kind of problem. **ValueError**: right type, unsuitable value (`int("abc")`). **TypeError**: wrong type altogether (`"3" + 4`). **KeyError**: missing dictionary key. **IndexError**: position outside a sequence. **ZeroDivisionError**, **FileNotFoundError**, **AttributeError** and **NameError** are just as descriptive. Learning to read these names is a big part of debugging.

You can raise exceptions yourself with `raise`. A function that receives impossible input should raise an exception with a clear message rather than return a strange value, because a strange value causes confusing problems later while an exception points straight at the cause. For problems specific to your program, define your own exception class by subclassing `Exception`; its name then documents exactly what went wrong.

## How

- `raise ValueError("message")` stops the function and starts the exception travelling up.
- Pick the closest built-in type: ValueError for bad values, TypeError for wrong types, KeyError and IndexError for lookups.
- Custom exceptions: `class OutOfStock(Exception): pass`. Subclass a built-in type if it fits (`class BadAge(ValueError)`).
- The message should say what was wrong and, if possible, what was expected.
- Unhandled exceptions stop the program with a traceback; read it from the bottom up.

## Common mistakes

**Returning a special value instead of raising.** Returning `-1` or `None` for bad input lets the problem travel on silently. Raise an exception with a message.

**Raising `Exception("...")` for everything.** Callers then cannot catch just your problem. Use a specific built-in type or your own class.

**Vague messages.** `raise ValueError("bad")` helps nobody. Include the value and what was expected.

**Subclassing `BaseException`.** Custom exceptions should subclass `Exception`; BaseException is for things like KeyboardInterrupt.

## Key points

- An exception stops normal flow and travels up until handled; unhandled, it ends the program with a traceback.
- The exception type names the kind of problem; the message gives details.
- `raise SomeError("clear message")` when input is impossible.
- Define `class MyError(Exception)` for problems specific to your program.
