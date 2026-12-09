# Polymorphism in action

Use len() and + on a string, a list and a tuple. Write a function that works with all of them and explain why it can.

## Hints

- Try len() and + on each of the three objects at the >>> prompt first.
- Your function can use + on its parameter without checking its type. Which three kinds of sequence support + with themselves?
- A function that returns seq + seq works for a string, a list and a tuple. Call it with each one.

## Explanation

double never checks what type seq is. It only uses +, and strings, lists and tuples all know how to add themselves to an object of their own kind. That is polymorphism. A common mistake is mixing kinds: "a" + [1] raises a TypeError, because a string does not know how to add a list.
