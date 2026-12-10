# Practice: The public names of a module

Write public_names(module) that returns the names a module offers to its users.

Specification:
- If the module defines __all__, return a sorted list of the names in it.
- Otherwise return a sorted list of the names in dir(module) that do not start with an underscore.

Examples:
- for a module with names helper, _secret and greet and no __all__, the result is ["greet", "helper"]
- with __all__ = ["greet"], the result is ["greet"]

Edge cases: works for real modules too: "sqrt" is in public_names(math) and no name starts with _.

## Hints

- hasattr(module, "__all__") tells you whether the module declares its public names.
- dir(module) lists every name; filter out those starting with _.
- Return sorted lists in both cases.

## Explanation

__all__ is the module author's own statement of what is public, so it wins when present. Otherwise the leading-underscore convention is the best guide; the result matches what from module import * would bring in.
