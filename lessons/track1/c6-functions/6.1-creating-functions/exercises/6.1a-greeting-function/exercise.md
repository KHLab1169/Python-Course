# Greeting function

Write greet(name) that returns a greeting string. Call it for three names and print the results.

## Hints

- Start with def greet(name): and indent the body.
- Build the greeting with an f-string and send it back with return, not print.
- Call it three times inside print(): print(greet('Ana')) and so on.

## Explanation

Returning the string instead of printing it lets the caller decide what to do with it: print it, save it, or put it in a list. A common mistake is printing inside the function and then printing its result, which shows the greeting followed by None.
