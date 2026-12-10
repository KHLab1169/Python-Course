scores = []
scores.append(int(input()))
scores.append(int(input()))
scores.append(int(input()))
scores.append(int(input()))
scores.append(int(input()))
scores.sort()
print(scores[::-1][:3])
print("lowest:", scores[0])
