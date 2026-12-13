from collections import deque

numbers = [42, 7, 19, 3, 88, 25, 61, 11]
print("Three smallest:", sorted(numbers)[:3])
print("Three largest: ", sorted(numbers)[-3:])
recent = deque(maxlen=5)
for number in range(1, 9):
    recent.append(number)
print("Last five added:", list(recent))
