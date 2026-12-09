# Examples for 8.1

## Worked example: Raising built-in and home-made exceptions

Python raises exceptions itself when something goes wrong, and raise lets you do the same. Read a traceback from the bottom: the last line names the kind of problem and gives the message. Your own exception is just a class that inherits from Exception.

## Example 1: Raising errors for impossible input

Each problem gets the most fitting exception type and a message that says what was expected. The call with 150 raises a ValueError, which stops the program and shows the message; the next lesson shows how to catch it and carry on.

## Example 2: Your own exception class

The name `OutOfStock` tells callers exactly what happened, and the traceback shows it with your message. It inherits from Exception, as the first line shows, so it behaves like any built-in exception, and the next lesson shows how callers catch exactly this one.
