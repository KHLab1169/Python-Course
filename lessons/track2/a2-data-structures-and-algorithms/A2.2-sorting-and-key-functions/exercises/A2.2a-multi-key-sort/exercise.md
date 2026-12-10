# Multi-key sort

Sort employee dicts by department ascending, then salary descending, with one sorted() call.

## Hints

- A key function can return a tuple, and tuples compare item by item.
- You want department ascending and salary descending in the same call.
- For a number, negating it flips the order: key=lambda e: (e["dept"], -e["salary"]).

## Explanation

The tuple key sorts by department first and only looks at salary to break ties. Negating salary reverses that part alone, which reverse=True cannot do. For keys that cannot be negated, such as strings, sort twice: first by the secondary key, then by the primary, relying on stability.
