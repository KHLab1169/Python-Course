# Command dispatcher

Use match/case to handle 'go north', 'take lamp', 'quit' and a default for unknown commands.

## Hints

- Split the command into words with .split() and match on the resulting list.
- A pattern like case ["go", direction]: captures the second word into a variable.
- Add a guard with if to check the direction, use | to accept 'quit' or 'exit', and finish with case _: as the default.

## Explanation

Matching on the list of words lets each case describe the command's shape and pull out its parts. Cases are tried top to bottom, so the guarded go case must come before the catch-all go case. The final case _ guarantees every input gets an answer.
