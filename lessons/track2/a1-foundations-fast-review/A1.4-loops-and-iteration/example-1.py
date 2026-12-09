names = ["Ada", "Grace", "Linus"]
scores = [92, 88, 75]
for rank, (name, score) in enumerate(zip(names, scores), start=1):
    print(f"{rank}. {name:<6} {score}")

try:
    for pair in zip(names, [1, 2], strict=True):
        pass
except ValueError as error:
    print("ValueError:", error)
print(list(zip(names, [1, 2])), "- plain zip silently drops Linus")