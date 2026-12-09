numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

evens = numbers[1::2]       # start at position 1 (the number 2), take every second item
odds = numbers[::2]         # start at position 0 (the number 1), take every second item
backwards = numbers[::-1]   # a step of -1 walks from the end to the start

print("Evens:", evens)
print("Odds:", odds)
print("Reversed:", backwards)