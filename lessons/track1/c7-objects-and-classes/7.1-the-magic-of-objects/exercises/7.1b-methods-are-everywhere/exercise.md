# Methods are everywhere

Call two methods each on a string, a list and a dict. Use dir() to find one method you did not know and try it.

## Hints

- Methods are called with a dot: text.upper(), items.append(4), ages.get("Ana").
- dir(object) returns a list of every name the object has. The ones starting with _ are special internals you can skip for now.
- Pick any name from dir("text") you have not seen, such as zfill, center or swapcase, and call it to see what it does.

## Explanation

Strings, lists and dictionaries are all objects, and methods are functions that belong to an object. dir() is the quickest way to discover what an object offers; help(str.zfill) then explains one method. A common mistake is forgetting the parentheses: text.upper without () gives you the method itself instead of calling it.
