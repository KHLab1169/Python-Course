password = input("Choose a password: ")

# 'in' looks for the text "7" anywhere in the password
print("Contains a 7:", "7" in password)

# >= compares two numbers and gives True or False (more on this in chapter 5)
print("At least 8 characters:", len(password) >= 8)

# Sample run:
# Choose a password: sunny7day
# Contains a 7: True
# At least 8 characters: True