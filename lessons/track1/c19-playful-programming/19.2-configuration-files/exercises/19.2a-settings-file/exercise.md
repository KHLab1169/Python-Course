# Settings file

Move a greeting and a number of repetitions from your code into settings.ini and read them with configparser.

## Hints

- Write settings.ini with a [greeting] section and three lines: message = ..., name = ..., repeat = ...
- In the program, create configparser.ConfigParser() and call config.read('settings.ini').
- Read text with config['greeting']['message'] and the number with config.getint('greeting', 'repeat'), then loop.

## Explanation

The program no longer contains the greeting or the count, so anyone can change them by editing a text file. Note that config.read() silently does nothing if the file is missing, and the next line then fails with a KeyError; the next exercise fixes that. Run the program from the folder that contains settings.ini, because the file name is relative to the current folder.
