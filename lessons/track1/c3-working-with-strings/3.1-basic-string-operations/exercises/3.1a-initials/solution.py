first = input("First name: ")
last = input("Last name: ")

# Take the first character of each name and make it a capital letter.
# upper() is a string method; lesson 3.4 covers string methods.
initials = first[0].upper() + "." + last[0].upper() + "."
print(initials)

# Sample run:
# First name: ada
# Last name: lovelace
# A.L.