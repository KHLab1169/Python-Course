# Shared vs instance data

Demonstrate a shared class attribute against instance attributes by counting instances created.

## Hints

- Put count = 0 in the class body, not in __init__.
- Increase it inside __init__ through the class name, as in Widget.count += 1.
- Try self.count += 1 as well and print both Widget.count and the instance's count to see the difference.

## Explanation

Attribute lookup checks the instance first and then the class, which is why b.count shows the shared value. Assignment through self always writes to the instance, so self.count += 1 quietly creates a per-object copy and the class counter never moves. Printing obj.__dict__ is the quickest way to see what an object really owns.
