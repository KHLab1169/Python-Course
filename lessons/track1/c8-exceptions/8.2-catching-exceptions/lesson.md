# Catching exceptions

try and except, catching several kinds, catching the exception object, and catching everything (and why that is risky).

## Idea

A **try statement** lets your program handle an exception instead of crashing. Put the risky code in the `try` block and the recovery code in an `except` block. If the try block runs without trouble, the except block is skipped. If an exception of the named type happens, Python jumps straight to the matching except block, and the program carries on after it.

Be specific about what you catch. `except ValueError:` handles only bad values, so other bugs still show up loudly. You can have several except blocks for different problems, or group types in a tuple: `except (ValueError, ZeroDivisionError):`. Writing `except ValueError as error:` gives you the exception object, so you can show or log its message.

A bare `except:` catches everything, even Ctrl+C, and `except Exception:` still catches almost everything, including bugs like a misspelled variable name. That hides problems instead of handling them, so use it only at the very top of a program to log unexpected errors, never to make an error message "go away". Also keep the try block small: only the lines that can fail in the way you are handling.

## How

- `try:` risky code, then `except SomeError:` what to do if that error happens.
- Several except blocks are checked in order; the first matching one runs.
- `except (TypeError, ValueError):` handles several types the same way.
- `except ValueError as error:` names the exception; `str(error)` is its message.
- Catching a type also catches its subclasses (`except LookupError` covers KeyError and IndexError).
- Avoid bare `except:`; catch the specific errors you expect.

## Common mistakes

**A bare `except:` that hides bugs.** A typo inside the try block becomes "something went wrong". Catch the specific types you expect.

**A try block that is too big.** Wrapping fifty lines makes it unclear which line failed. Wrap only the risky call.

**Catching and doing nothing.** `except ValueError: pass` throws the problem away. At least log or report it.

**Catching before checking whether it can happen.** Use `try` for things you cannot easily check in advance, such as parsing text or opening files.

## Key points

- `try` / `except` turns a crash into handled recovery.
- Catch specific exception types; several except blocks or a tuple handle different cases.
- `except Error as e:` gives access to the message.
- Keep try blocks small and avoid bare `except:`.
