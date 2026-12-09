answers = ["twelve", "-3", "", "7"]     # stands in for what a user types

chosen = None
for text in answers:
    print("How many tickets? " + text)
    try:
        number = int(text)
    except ValueError:
        print("  Please type digits, like 7.")
        continue
    if number <= 0:
        print("  It must be greater than zero.")
        continue
    chosen = number
    break

print("You chose", chosen)