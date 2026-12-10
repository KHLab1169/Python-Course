def first_negative(numbers):
    """Return the first negative number, or None if there is none."""
    for n in numbers:
        if n < 0:
            return n          # leaves the function, and the loop, right here
    return None

print(first_negative([4, 7, -2, 9, -5]))
print(first_negative([1, 2, 3]))

def is_leap(year):
    """Gregorian rule: every 4 years, except centuries, except every 400 years."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

print([y for y in (1900, 2000, 2024, 2026) if is_leap(y)])