names = ["Cy", "Ada", "Ben"]
scores = [71, 93, 85]

for place, (name, score) in enumerate(sorted(zip(scores, names), reverse=True), start=1):
    print(f"{place}. {score} {name}")

for i, name in enumerate(names):
    print(i, name)

print(list(zip("abc", [1, 2, 3, 4])))