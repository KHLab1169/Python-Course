# News item

Write a NewsItem class with title, link and source attributes.

## Hints

- Give the class an __init__ that takes title, link and source and stores each one on self.
- Add __str__ so print(item) shows something readable, for example '[source] title'.
- Add __repr__ too, so a list of items prints nicely in the interpreter.

## Explanation

A small class gives every headline the same shape, no matter which feed it came from, so the rest of the program does not care about RSS details. __str__ is for people reading output; __repr__ is for you while debugging. The !r in the f-string adds quotes around the strings.

## Checklist

- Write a NewsItem class with title, link and source attributes
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
