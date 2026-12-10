import configparser

text = """
[window]
title = My Tea Timer
width = 400
fullscreen = no

[timer]
minutes = 4
"""

config = configparser.ConfigParser()
config.read_string(text)                    # usually: config.read("settings.ini")

print(config["window"]["title"])
print(config.getint("window", "width") + 100)          # values are text unless you ask
print(config.getboolean("window", "fullscreen"))       # yes/no, on/off, true/false, 1/0
print(config.getint("timer", "seconds", fallback=0))   # a missing setting uses the fallback
print(config.sections())
