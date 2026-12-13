guests = ["Ana", "Ben", "Chloe", "Dev"]
name = input("Your name: ")
print(name, "is invited:", name == guests)
print("Number of guests:", len(guests))
print("First alphabetically:", min(guests))
print("Last alphabetically:", max(guests))
