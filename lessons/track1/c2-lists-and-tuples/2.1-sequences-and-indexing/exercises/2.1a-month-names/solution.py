# All twelve month names in order; January is at position 0
months = ["January", "February", "March", "April", "May", "June",
          "July", "August", "September", "October", "November", "December"]

# The user thinks of January as 1, so subtract 1 to get the list position
number = int(input("Month number (1-12): "))
print(months[number - 1])

# Sample run:
# Month number (1-12): 10
# October