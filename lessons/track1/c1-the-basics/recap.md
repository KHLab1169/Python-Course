# Recap: The basics

## Summary

- The interactive interpreter shows the value of every expression you type, which makes it a handy calculator and testing ground.
- Numbers come as integers and floats; / gives a float, // rounds down, % gives the remainder and ** raises to a power.
- Variables are names for values, and input() reads text from the user that you convert with int() or float().
- Functions are called with brackets, and modules such as math must be imported before you use them.
- Programs are saved in .py files and run from IDLE or a terminal; comments start with #.
- Strings can use single, double or triple quotes; backslashes start escapes unless the string is raw.

## Functions

| Call | What it does |
| --- | --- |
| print(value, ...) | Shows values on the screen, separated by spaces. |
| input(prompt) | Shows a prompt and returns what the user types, as a string. |
| int(x) | Converts a string or number to a whole number. |
| float(x) | Converts a string or number to a floating-point number. |
| abs(number) | Returns the absolute value of a number. |
| round(number, ndigits) | Rounds a number, optionally to a number of decimal places. |
| pow(x, y) | Returns x raised to the power y, like x ** y. |
| help() | Opens Python's built-in help, or help(thing) for one object. |
| import module | Makes a module available, used as module.name. |
| from module import name | Brings one name from a module so you can use it directly. |
| math.sqrt(x) | Returns the square root of x. |
| math.floor(x), math.ceil(x) | Round down or up to a whole number. |
| cmath.sqrt(x) | Square root that also works for negative numbers, returning a complex number. |
| str(x) | Returns a readable string version of a value. |
| repr(x) | Returns a string version of a value as you would write it in code. |

## Next

Chapter 2 introduces lists and tuples, so instead of one value per variable you can keep whole collections of values together.
