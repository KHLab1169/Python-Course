url = "https://www.python.org"

# 'https://www.' is 12 characters long, so 'python' starts at position 12
# and ends just before position 18
print(url[12:18])

# The same slice, using a negative end to drop the last four characters '.org'
print(url[12:-4])