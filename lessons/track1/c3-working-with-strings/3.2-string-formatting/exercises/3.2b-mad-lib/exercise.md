# Mad lib

Ask for a noun, a verb and an adjective, then print a short silly sentence built with an f-string.

## Hints

- Ask three questions with input() and store each answer in its own variable.
- Start the string with f, then put the variable names inside {} where the words should go.
- Read the sentence back to check the words land in sensible places.

## Explanation

The f prefix tells Python to replace each {name} with the value of that variable. Leaving out the f is the usual mistake: the braces then print literally as {noun}.
