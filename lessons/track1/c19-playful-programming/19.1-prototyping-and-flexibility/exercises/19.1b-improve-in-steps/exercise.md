# Improve in steps

Make the three improvements one at a time, running the program after each.

## Hints

- Make one improvement, run the program, and only then start the next one.
- For saving, json.dumps(todos) writes the list as text and json.loads reads it back; load at the start and save after each change.
- For done, show numbers with enumerate(todos, start=1), then pop(number - 1). Check the number is valid before using it.

## Explanation

Each improvement touched only a few lines, so when something broke it was obvious which change caused it. Saving after every change, instead of only on quit, means nothing is lost if the program crashes or the window is closed. A common mistake is forgetting that the list shown to users starts at 1 while Python's indexes start at 0.
