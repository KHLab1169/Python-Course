# Recap: Playful programming

## Summary

- Python is made for prototyping: write a rough version quickly, then improve it in small steps.
- Run the program after every change so you always know what broke it.
- Configuration files let people change settings without editing code; configparser reads them.
- Load defaults first, then the file, so missing settings never crash the program.
- logging replaces print for messages about what the program is doing, with levels to filter them.
- Logs can go to a file with timestamps, ready for when something goes wrong.

## Functions

| Call | What it does |
| --- | --- |
| configparser.ConfigParser() | An object that reads and holds settings. |
| config.read(filename) | Reads a settings file; returns the files it found. |
| config.read_string(text) / read_dict(d) | Reads settings from a string or a dictionary. |
| config[section][key] | Reads a setting as text. |
| config.getint / getfloat / getboolean | Reads a setting as a number or True/False. |
| fallback=value | The value to use when a setting is missing. |
| logging.basicConfig(...) | Sets the level, format and destination of log messages. |
| logging.getLogger(name) | Gets a named logger for a module. |
| log.debug / info / warning / error / critical | Logs a message at that level. |
| %(asctime)s, %(levelname)s, %(message)s | Placeholders for the log format. |
| json.dumps / json.loads | Turn a list into text to save, and back again. |

## Next

The concepts part is done. Project 1 puts it to work: a program that turns plain text into a web page.
