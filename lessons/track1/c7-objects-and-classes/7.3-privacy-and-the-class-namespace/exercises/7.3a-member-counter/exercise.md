# Member counter

Give a Member class a class attribute that counts how many members have been created.

## Hints

- Put count = 0 directly inside the class body, not inside a method.
- In __init__, increase the class's value with Member.count += 1.
- Create three members in a loop and print Member.count.

## Explanation

count lives on the class, so there is one value for all members, while each member has its own name. Writing Member.count += 1 updates that shared value. The classic mistake is self.count += 1: it reads the class value, adds 1, and then stores the result as a new attribute on that one member, so the class count never changes.
