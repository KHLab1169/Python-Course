# Clean up

Write a function that divides one number by another, prints a friendly message when the second is zero, and prints 'done' in finally whether it worked or not. Test it with 6 and 3, then with 1 and 0.

## Hints

- Put the division inside try and print the result.
- Catch ZeroDivisionError and print a friendly message.
- Print "done" in finally: it runs whether the division worked or not.

## Explanation

finally runs whether the try block worked, failed or raised something unexpected, so cleanup code (like closing a file, which chapter 11 shows) always happens. Here it simply proves the point by printing done every time.
