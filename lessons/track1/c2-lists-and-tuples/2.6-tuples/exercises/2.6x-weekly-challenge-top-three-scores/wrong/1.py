scores = [int(input()) for _ in range(5)]
scores.sort()
print(scores[-3:])
print("lowest:", scores[0])
