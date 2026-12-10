# --- settings.ini ---
[greeting]
message = Good morning
name = Ada
repeat = 3

# --- greet.py ---
import configparser

# Read message, name and repeat from the [greeting] section of settings.ini,
# then print "message, name!" repeat times.
