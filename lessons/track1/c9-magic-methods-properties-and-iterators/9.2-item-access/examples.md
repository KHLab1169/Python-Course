# Examples for 9.2

## Worked example: A playlist that behaves like a list

len(mix) calls __len__, mix[0] calls __getitem__, assignment calls __setitem__ and del calls __delitem__. The for loop works too: Python keeps calling __getitem__ with 0, 1, 2 ... until it raises IndexError.

## Example 1: A playlist that works with len, [], del and for

Each piece of familiar syntax calls one special method. Passing the index straight to the inner list gives negative indices and slices for free. Because `__getitem__` accepts 0, 1, 2..., `in` and the `for` loop work without any extra code.

## Example 2: A list subclass and a computed sequence

`History` changes only `append`; sorting, counting and printing all come from `list`. `Squares` stores nothing at all: each item is computed when asked for. (`49 in sq` works because Python tries 0, 1, 2... until it finds 49; asking for a number that is not a square would loop forever.)
