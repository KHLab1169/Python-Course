# Ask for the age; int() converts the typed text into a whole number
age = int(input("How old are you? "))

# A year has about 365 days (we ignore leap years here)
days = age * 365

# print() puts a space between the pieces separated by commas
print("You are about", days, "days old.")

# Sample run:
# How old are you? 30
# You are about 10950 days old.