# --- settings.ini ---
[greeting]
message = Good morning
name = Ada
repeat = 3

# --- greet.py ---
import configparser

config = configparser.ConfigParser()
config.read("settings.ini")                       # the file next to the program

message = config["greeting"]["message"]
name = config["greeting"]["name"]
repeat = config.getint("greeting", "repeat")      # convert "3" to 3

for _ in range(repeat):
    print(f"{message}, {name}!")

# Output:
# Good morning, Ada!
# Good morning, Ada!
# Good morning, Ada!
# Change settings.ini (no code changes) and run it again to see the difference.
