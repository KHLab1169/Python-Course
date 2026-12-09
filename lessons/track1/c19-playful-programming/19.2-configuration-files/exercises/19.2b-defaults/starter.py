# --- greet.py ---
import configparser

DEFAULTS = {"message": "Hello", "name": "world", "repeat": "1"}

# Same [greeting] section and keys as 19.2a. The tests write their own settings.ini files,
# so this box only needs greet.py. Fall back to DEFAULTS when the file or a setting is missing,
# and when repeat is not a whole number.
