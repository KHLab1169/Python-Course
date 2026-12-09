# Examples for 8.3

## Worked example: else runs on success, finally always runs

The else block runs only when the try block raised nothing. The finally block runs in every case, even after a return, which makes it the place for cleanup. Notice that finally prints before the caller gets the returned value.

## Example 1: else for success, finally for cleanup

Both calls print "done with" even though each `return` happens before it: `finally` runs on the way out. The `else` block runs only for "25", the call where `int()` succeeded.

## Example 2: Exceptions travel up the call stack

The ValueError happens deep inside `parse_price`, passes up through `order_total` without being caught, and is handled in `checkout`, which is the level that knows what to tell the user. The lower functions stay simple.
