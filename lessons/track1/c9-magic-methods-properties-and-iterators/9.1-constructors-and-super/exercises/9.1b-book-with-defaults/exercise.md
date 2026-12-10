# Book with defaults

Give a Book class an __init__ with a default year, and a __repr__ that prints nicely.

## Hints

- Give year a default in the parameter list: def __init__(self, title, author, year=None).
- __repr__ returns a string; Python uses it when it shows the object, for example inside a list.
- A good repr looks like the code that would recreate the object, such as Book('Dune', 'Frank Herbert', 1965). Use !r to put quotes around the strings.

## Explanation

Without __repr__, printing a list of books shows something like <__main__.Book object at 0x7f...>, which tells you nothing. A repr that looks like the constructor call is easy to read and easy to paste back into Python. None is a better default than 0 for an unknown year, because 0 looks like a real year.
