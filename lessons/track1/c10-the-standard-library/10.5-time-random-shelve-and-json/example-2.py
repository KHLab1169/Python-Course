import json
import random
from pathlib import Path

random.seed(42)
rolls = [random.randint(1, 6) for _ in range(10)]
print("rolls:", rolls)
deck = ["A", "K", "Q", "J", "10"]
random.shuffle(deck)
print("shuffled:", deck, "| pick:", random.choice(deck))

progress = {"name": "Noor", "lessons_done": 27, "streak": [1, 2, 3], "finished": False}
Path("progress.json").write_text(json.dumps(progress, indent=2))
loaded = json.loads(Path("progress.json").read_text())
print(loaded == progress, loaded["lessons_done"])
print(Path("progress.json").read_text())