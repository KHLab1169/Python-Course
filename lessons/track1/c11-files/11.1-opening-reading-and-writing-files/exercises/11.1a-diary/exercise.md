# Diary

Append a dated line to diary.txt every time the program runs, then print the whole file.

## Hints

- Open diary.txt in "a" mode so earlier entries are kept and the file is created the first time.
- date.today() from the datetime module gives today's date; put it at the start of the line with an f-string, and end the line with \n.
- After closing the file, open it again in "r" mode and print f.read() to show every entry so far.

## Explanation

Mode "a" is the key choice: with "w" every run would wipe out yesterday's entries. Always close a file you wrote to, because Python may hold the text in memory until the file is closed. The next lesson shows the with statement, which closes files for you.
