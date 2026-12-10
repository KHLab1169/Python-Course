import json

# Scores as JSON text (chapter 11 saves text like this to a file)
text = '{"Ada": 120, "Ben": 90}'
scores = json.loads(text)

name = input("Player name: ")
points = int(input("Points: "))

# Keep only each player's best score
scores[name] = max(points, scores.get(name, 0))

text = json.dumps(scores, sort_keys=True)
print(text)

# Sample run:
# Player name: Cy
# Points: 75
# {"Ada": 120, "Ben": 90, "Cy": 75}
