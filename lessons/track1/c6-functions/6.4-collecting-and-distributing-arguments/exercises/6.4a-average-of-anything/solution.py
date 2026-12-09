def average(*numbers):
    """Return the average of any number of arguments, or 0 if none are given."""
    if not numbers:              # an empty tuple counts as false
        return 0
    return sum(numbers) / len(numbers)

print(average(4, 8, 6))
print(average(10))
print(average())