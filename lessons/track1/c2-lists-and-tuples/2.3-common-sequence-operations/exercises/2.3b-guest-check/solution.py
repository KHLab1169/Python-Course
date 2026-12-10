guests = ["Ana", "Ben", "Chloe", "Dev"]

name = input("Your name: ")

# 'in' gives True or False. Making decisions with it (if) comes in chapter 5.
print(name, "is invited:", name in guests)

print("Number of guests:", len(guests))
print("First alphabetically:", min(guests))
print("Last alphabetically:", max(guests))

# Sample run:
# Your name: Ben
# Ben is invited: True
# Number of guests: 4
# First alphabetically: Ana
# Last alphabetically: Dev