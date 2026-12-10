# Defaults

Give the program sensible defaults when the settings file or a setting is missing.

## Hints

- config.read() returns the list of files it managed to read. An empty list means the file was missing.
- Load your defaults first with config.read_dict({'greeting': {...}}), then call config.read(). Settings in the file replace the defaults, and anything the file leaves out keeps its default.
- getint raises ValueError for text like 'lots'; catch it and fall back to the default.

## Explanation

Loading the defaults first and the file second gives a simple rule: the file wins where it says something, the defaults fill every gap. Values in read_dict must be strings, just as they would be in the file. Telling the user when a default was used saves a lot of confusion when a setting seems to be ignored.
