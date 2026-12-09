# Configuration files

Moving settings out of your code into a configuration file with configparser.

## Idea

Values that may change (a window title, a timeout, a file path, the number of retries) do not belong inside the code. Put them in a **configuration file**, and the program's behaviour can be adjusted without editing or even understanding the code. Users can keep their own settings, and the same program can run differently on a laptop and a server.

Python's `configparser` reads the INI format: sections in square brackets and `key = value` lines below them. It is plain text that anyone can edit. `config.read("settings.ini")` loads it; `config["section"]["key"]` reads a value as text, and `getint`, `getfloat` and `getboolean` convert it (the last one understands yes/no, on/off, true/false, 1/0). A missing file is not an error: `read` simply returns an empty list, so the program must cope.

A robust pattern is **defaults first, file second**: load sensible defaults in the code, then read the file on top so that any value it sets wins and anything it leaves out keeps its default. Validate the values (is the number in range? does the folder exist?) and report problems clearly instead of crashing deep inside the program. JSON and TOML (`tomllib`, built in since Python 3.11) are common alternatives for configuration files.

## How

- INI format: `[section]` lines, then `key = value`; `#` or `;` start comments.
- `config = configparser.ConfigParser()`; `config.read("settings.ini")` returns the list of files it read.
- `config["window"]["title"]` gives text; `config.getint("window", "width")`, `getfloat`, `getboolean`.
- Fallbacks: `config.getint("timer", "minutes", fallback=4)`.
- Defaults first: `config.read_dict({...})` then `config.read(file)`.
- `tomllib.load(f)` reads TOML (open the file in binary mode); `json.load` reads JSON.

## Common mistakes

**Assuming the file exists.** `read` does not raise for a missing file. Check its return value or rely on defaults.

**Treating every value as the right type.** INI values are text: `"no"` is a truthy string. Use `getboolean`, `getint` and friends.

**Putting passwords in a config file in your repository.** Keep secrets in environment variables or a file excluded from git.

**Crashing deep in the program on a bad setting.** Validate when loading and report the problem clearly.

## Key points

- Move changeable values out of the code into a configuration file.
- `configparser` reads INI files; `getint`, `getfloat` and `getboolean` convert values.
- Load defaults first and the file second, so the file wins and missing keys keep defaults.
- Validate settings when loading and report problems clearly.
