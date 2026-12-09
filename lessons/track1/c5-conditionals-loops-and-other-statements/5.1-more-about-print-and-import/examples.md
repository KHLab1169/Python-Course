# Examples for 5.1

## Worked example: Controlling what print writes

print puts a space between values and a newline at the end; sep and end change those. as gives something you import a shorter or clearer name.

## Example 1: Building lines with sep and end

`sep` builds a date, a CSV line and a chain of numbers. The loading dots stay on one line because `end=""` stops the newline; the final `print(" done")` finishes it.

## Example 2: Import with a different name

`stats` is shorter to type than `statistics`, and `square_root` reads more clearly than `sqrt` to a beginner. The module and function are exactly the same; only the name in your file changes.
