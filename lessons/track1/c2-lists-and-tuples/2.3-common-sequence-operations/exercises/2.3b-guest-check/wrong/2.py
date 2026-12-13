guests = ["Dev", "Ana", "Chloe", "Ben"]
name = input("Your name: ")
print(name, "is invited:", name in guests)
print("Number of guests:", len(guests))
print("First alphabetically:", guests[0])
print("Last alphabetically:", guests[-1])
