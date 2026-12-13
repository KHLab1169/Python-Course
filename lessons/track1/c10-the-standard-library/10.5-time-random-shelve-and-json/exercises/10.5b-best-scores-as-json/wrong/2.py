import json

scores = json.loads('{"Ada": 120, "Ben": 90}')
name = input("Player name: ")
points = int(input("Points: "))
scores[name] = max(points, scores.get(name, 0))
print(scores)
