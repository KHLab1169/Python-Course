# Recap: Exceptions

## Summary

- An exception is Python's way of reporting a problem; unhandled, it stops the program and prints a traceback.
- raise signals a problem yourself; custom exceptions are classes that inherit from Exception.
- try/except catches specific exceptions; as err gives you the exception object and its message.
- else runs only when nothing went wrong, and finally always runs, which makes it the place for cleanup.
- Exceptions travel up through function calls until something handles them.
- Trying first and handling failure is often clearer than checking first; warnings report softer problems without stopping.

## Functions

| Call | What it does |
| --- | --- |
| raise Exception(message) | Raises an exception with a message. |
| class MyError(Exception) | Defines your own kind of exception. |
| try: ... except Kind: | Runs code and handles one kind of exception. |
| except Kind as err | Catches the exception and names the exception object. |
| else: | In a try statement, runs only if no exception was raised. |
| finally: | In a try statement, always runs, whatever happened. |
| ValueError, TypeError | Right kind but bad value; wrong kind of value. |
| KeyError, IndexError | A missing dictionary key; a position outside a sequence. |
| ZeroDivisionError, FileNotFoundError | Dividing by zero; opening a file that does not exist. |
| traceback.print_exc() | Prints the traceback of the exception being handled. |
| warnings.warn(message, category) | Issues a warning without stopping the program. |
| warnings.simplefilter(action, category) | Controls warnings, for example turning them into errors. |

## Next

Chapter 9 returns to classes and shows the special methods that let your own objects work with len(), square brackets, for loops and more.
