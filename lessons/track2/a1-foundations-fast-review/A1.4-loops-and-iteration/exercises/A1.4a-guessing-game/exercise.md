# Guessing game

The computer picks 1 to 100. Give higher/lower hints, allow 7 tries and report the attempt count.

## Hints

- random.randint(1, 100) picks the secret, and both ends are included.
- Loop while the number of valid attempts is below 7; convert the input with int() only after checking text.isdigit().
- Return or break as soon as the guess is right, and report the secret after the loop if the player runs out.

## Explanation

Separating hint() from the loop makes the rules testable without typing guesses. A while loop with an explicit counter lets invalid input skip the count with continue. Seven tries is enough to always win by halving the range each time, which is binary search, covered in 2.5.
