# Examples for 9.5

## Worked example: Generators produce values on demand

A function containing yield becomes a generator: calling it does not run the body, it returns an object that runs up to the next yield each time you ask for a value. Generator expressions look like list comprehensions with round brackets. send() is rarely needed, but it lets you pass values back in.

## Example 1: A paused function and a lazy pipeline

"(starting)" only appears at the first `next`, proving the body waits until asked. The pipeline passes one line at a time through `errors` and then `messages`. The last line adds up 100 squares without building a list.

## Example 2: Recursive generators and endless ones

`yield from` passes along every value from the recursive call, so any depth of nesting comes out flat. The ID generator never ends, but each `next` produces just one ID and remembers where it was.
