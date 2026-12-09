# Examples for P7.2

## Worked example: Drawing a tree with a recursive template loop

Adding recursive to a for loop lets you call loop(...) inside it to repeat the same block for the children. It is the template version of a function that calls itself.

## Example 1: Drawing threads with a recursive template

`recursive` lets the loop call itself with `loop(m.replies)`, so the same few lines draw replies to replies at any depth. Flask uses this same template engine, Jinja.

## Example 2: Posting a reply end to end

The reply was stored with `reply_to` 1, and the new thread with nothing (NULL). The second subject is a classic SQL injection attempt, but the `?` placeholders store it as plain text, and the table survives.
