import configparser
from pathlib import Path

Path("timer.ini").write_text("""
[timer]
minutes = 3
sound = no

[window]
title = Noor's Tea Timer
""")

config = configparser.ConfigParser()
config.read_dict({
    "timer": {"minutes": "4", "sound": "yes", "volume": "70"},
    "window": {"title": "Tea Timer", "width": "400"},
})
found = config.read(["timer.ini", "missing.ini"])
print("files read:", found)

print(config.getint("timer", "minutes"), config.getboolean("timer", "sound"))
print(config.getint("timer", "volume"), config["window"]["title"], config.getint("window", "width"))
print(config.getint("timer", "pause", fallback=10))