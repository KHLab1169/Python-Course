# Parse a config

The starter has a frozen dataclass Config (host, port, debug, tags, each with a default) and an exception class ConfigError whose errors attribute holds a list of messages.

Write parse_config(raw). raw is a dictionary, usually of strings (from environment variables or a file), but already-typed values must work too. Return a Config, or raise ConfigError with every problem:

- host: a non-empty string, stripped of spaces. Otherwise "host: must be a non-empty string".
- port: a whole number from 1 to 65535, given as an int or as text like "8080" (spaces around it are fine). Not True/False and not a float. Messages: "port: must be a whole number, got ..." and "port: must be between 1 and 65535, got ...".
- debug: True or False, or text: "true", "1", "yes", "on" mean True and "false", "0", "no", "off" mean False, in any case. Anything else is "debug: must be true or false, got ...".
- tags: a comma-separated string like "web, api" or a list of strings, giving a tuple of stripped, non-empty tags. Otherwise "tags: must be a comma-separated string or a list of strings".
- Any other key gives "name: unknown key", in alphabetical order, before the others.

Missing keys keep their defaults.

## Hints

- Collect errors in a list and the parsed values in a dictionary, then raise ConfigError(errors) if there are any, or return Config(**values).
- Port: reject bool and float first, then int(text.strip()) inside try/except ValueError, then check the range.
- Debug: never use bool(text). Compare text.strip().lower() with the two sets of spellings.

## Explanation

The parser is the one place that knows how text maps to types; everything after it gets a Config with a real int and a real bool. Explicit spellings for booleans avoid the bool("false") trap, rejecting unknown keys turns typos into errors, and collecting every problem lets someone fix a broken config in one pass.
