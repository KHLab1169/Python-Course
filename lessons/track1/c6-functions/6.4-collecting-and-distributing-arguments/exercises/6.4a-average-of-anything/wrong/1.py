def average(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)


print(average([4, 8, 6]))
