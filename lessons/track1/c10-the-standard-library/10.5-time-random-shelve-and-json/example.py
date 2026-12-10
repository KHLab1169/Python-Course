import json
import random
import shelve
from datetime import date

random.seed(1)                       # same "random" results on every run
print(random.randint(1, 6), random.choice(["red", "green", "blue"]))

print(date(2026, 10, 31).strftime("%A %d %B %Y"))

data = {"name": "Ada", "scores": [3, 7]}
text = json.dumps(data)              # dictionary -> JSON text
print(text, json.loads(text)["scores"])

shelf = shelve.open("demo_shelf")    # a dictionary saved on disk
shelf["visits"] = shelf.get("visits", 0) + 1
print("visits:", shelf["visits"])
shelf.close()