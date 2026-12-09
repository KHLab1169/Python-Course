scores = [input() for _ in range(5)]
scores.sort()
print(scores[::-1][:3])
print("lowest:", scores[0])
