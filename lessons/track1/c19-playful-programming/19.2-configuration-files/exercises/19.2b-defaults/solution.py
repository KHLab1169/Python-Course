# --- greet.py ---
# greet.py: works with a full settings file, a partial one, or none at all.
import configparser

DEFAULTS = {"message": "Hello", "name": "world", "repeat": "1"}

config = configparser.ConfigParser()
config.read_dict({"greeting": DEFAULTS})          # 1. start with the defaults
found = config.read("settings.ini")               # 2. the file overrides them, if it exists
if not found:
    print("(No settings.ini found, using the defaults.)")

section = config["greeting"]
message = section.get("message")
name = section.get("name")
try:
    repeat = section.getint("repeat")
except ValueError:                                 # e.g. repeat = lots
    print(f"(repeat should be a whole number, not {section.get('repeat')!r}; using 1.)")
    repeat = 1

for _ in range(repeat):
    print(f"{message}, {name}!")

# Three test runs:
# 1. No settings.ini at all:
#    (No settings.ini found, using the defaults.)
#    Hello, world!
# 2. settings.ini with only  name = Grace  and  repeat = 2  (message keeps its default):
#    Hello, Grace!
#    Hello, Grace!
# 3. settings.ini with  message = Hi  and  repeat = lots:
#    (repeat should be a whole number, not 'lots'; using 1.)
#    Hi, world!
