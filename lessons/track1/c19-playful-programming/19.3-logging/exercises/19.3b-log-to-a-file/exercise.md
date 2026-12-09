# Log to a file

Send log messages to a file with the time and level on each line.

## Hints

- basicConfig accepts filename='app.log' to write to a file instead of the screen.
- Use a format string with %(asctime)s for the time and %(levelname)s for the level; datefmt controls how the time looks.
- Set level=logging.DEBUG so every message is kept. Run the program twice and look at the file: new lines are added to the end.

## Explanation

With filename set, every message goes to app.log with a timestamp, which is invaluable when you need to know what a program did while nobody was watching. The file is opened in append mode, so it grows each run; pass filemode='w' to start fresh each time. Put the log file somewhere sensible, not in a folder that gets synced or shared by accident.
