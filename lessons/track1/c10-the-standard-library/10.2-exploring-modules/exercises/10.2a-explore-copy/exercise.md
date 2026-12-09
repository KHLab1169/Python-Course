# Explore copy

Use dir, help and __file__ on the copy module and list the public names it offers.

## Hints

- Start with import copy, then try dir(copy). Names that start with an underscore are private helpers you can ignore.
- Use a list comprehension with if not name.startswith("_") to keep only the public names. copy.__file__ tells you where the source file is.
- help(copy) prints the full documentation. Print just the first line of copy.__doc__ with .splitlines()[0] to keep it short.

## Explanation

dir() shows everything, including names the module imported for its own use, so __all__ is the more reliable list of what the authors intended you to use. The exact list depends on your Python version, so yours may differ slightly. Opening the file shown by __file__ in an editor is a great way to see real Python code, as long as you do not change it.
