import json
from pathlib import Path

def fall_speed(score):
    return min(4 + score // 5, 12)               # faster every 5 points, up to 12

def spawn_every(score):
    return max(30 - score, 8)                    # frames between rocks, never below 8

for score in [0, 5, 10, 22, 50]:
    print(f"score {score:2}: speed {fall_speed(score):2}, a rock every {spawn_every(score):2} frames")

SCORES = Path("highscore.json")

def save_high_score(score):
    best = json.loads(SCORES.read_text())["best"] if SCORES.exists() else 0
    if score > best:
        SCORES.write_text(json.dumps({"best": score}))
        return f"new high score: {score}"
    return f"score {score}, best is still {best}"

print(save_high_score(14))
print(save_high_score(9))
print(save_high_score(21))