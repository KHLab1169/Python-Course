import json

scores = json.loads('{"Ada": 120, "Ben": 90}')
name = input("Player name: ")
points = int(input("Points: "))
scores[name] = points
print(json.dumps(scores, sort_keys=True))
