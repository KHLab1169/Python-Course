# Parameters and changing them

Parameters as local names, why changing a number inside a function does not affect the caller, and why changing a list does.

## Idea

**Parameters** are the names in the `def` line; **arguments** are the values you pass when calling. When a function is called, each parameter becomes a new **local name** that refers to the matching argument. The names exist only while the function runs, and they are separate from the caller's names, even if they happen to be spelled the same.

So what happens if a function changes a parameter? It depends on what "change" means. **Reassigning** a parameter (`number = number + 10`) only moves the local name to a new value; the caller's variable is untouched. **Mutating** the object the parameter refers to (`items.append(x)`) changes that one shared object, and the caller sees the change, because both names point at the same list.

This is not a special rule for functions: it is exactly how `b = a` behaves with lists (lesson 2.4). Numbers, strings and tuples cannot be mutated, so a function can never change them for the caller. Lists, dictionaries and sets can. When a function should not touch the caller's list, it should build and return a new one instead.

## How

- Each call creates fresh local names for the parameters, pointing at the arguments.
- Reassigning a parameter (`x = ...`) never affects the caller.
- Mutating a mutable argument (`lst.append`, `d[key] = ...`, `lst.sort()`) does affect the caller.
- To avoid surprises, copy first (`items = list(items)`) or return a new object.
- Never use a mutable default like `def f(items=[])`: the same list is reused on every call. Use `items=None` and create the list inside.

## Common mistakes

**Expecting a function to change the caller's number.** `def inc(x): x += 1` does nothing outside. Return the new value: `count = inc(count)`.

**Changing a list the caller still needs.** Sorting or appending to a parameter changes the caller's list too. Work on a copy if that is not intended.

**Using `[]` or `{}` as a default value.** The default is created once and shared by every call. Use `None` and create it inside.

## Key points

- Parameters are new local names for the arguments, created on every call.
- Reassigning a parameter never affects the caller; mutating a list or dictionary does.
- Return new objects when you do not want to change the caller's data.
- Use `None` as the default for optional lists and dictionaries.
