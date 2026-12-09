# Practice: Settings with defaults and checks

Read an application's settings from an INI file with configparser, falling back to defaults and refusing bad values.

Specification: load_settings(text) reads INI text and returns a dict with exactly these keys, from the [server] section:
- host: text, default "127.0.0.1"
- port: a whole number from 1 to 65535, default 8080
- debug: a boolean, default False (configparser accepts yes/no, on/off, true/false, 1/0)
- workers: a whole number of at least 1, default 4
A missing [server] section or missing keys use the defaults. A value of the wrong type or out of range raises ValueError whose message names the key. Keys other than these are ignored.

Example: load_settings("[server]\nport = 9000\ndebug = yes\n") returns {"host": "127.0.0.1", "port": 9000, "debug": True, "workers": 4}.

## Hints

- Load the defaults first with parser.read_dict({"server": DEFAULTS}) (all values as text), then parser.read_string(text) on top: the file overrides what it sets.
- section.getint("port") and section.getboolean("debug") convert the text and raise ValueError on bad input.
- Wrap each conversion in try/except ValueError and raise a new ValueError that names the key; then check the ranges.

## Explanation

Checking settings once at start-up, with messages that name the key, turns a confusing crash an hour later into an immediate, fixable error. Reading defaults into the parser first means there is one place that lists every setting and its default, and getboolean already understands the yes/no, on/off spellings people actually write in config files.
