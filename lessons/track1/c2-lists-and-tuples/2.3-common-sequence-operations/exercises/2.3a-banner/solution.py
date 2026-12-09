word = input("Word for the banner: ")

# The box is the word plus a star and a space on each side
width = len(word) + 4

print("*" * width)              # top border
print("* " + word + " *")       # the word with a star and space on each side
print("*" * width)              # bottom border

# Sample run:
# Word for the banner: Python
# **********
# * Python *
# **********