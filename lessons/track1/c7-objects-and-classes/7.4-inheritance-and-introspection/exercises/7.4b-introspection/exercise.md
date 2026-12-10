# Introspection

For a list of mixed objects, use isinstance and hasattr to print which ones are strings and which have an append method.

## Hints

- isinstance(thing, str) answers whether something is a string.
- hasattr(thing, "append") answers whether an object has a method or attribute with that name.
- Loop over the mixed list and print both answers for each item. getattr(thing, "upper", None) is a related trick that returns the method or None.

## Explanation

isinstance checks the type, while hasattr checks behaviour: does the object have what you need? Checking behaviour is often more flexible, because it also accepts new types you did not think of. A common mistake is passing the attribute name without quotes, hasattr(thing, append), which fails because append is not a variable.
