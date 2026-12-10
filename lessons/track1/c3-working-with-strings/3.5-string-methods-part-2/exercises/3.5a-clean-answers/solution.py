answer = input("Do you want to continue? (yes/no) ")

# Remove surrounding spaces, then make it lowercase so YES, Yes and yes all match
cleaned = answer.strip().lower()

# 'in' checks the cleaned answer against the accepted spellings.
# Acting on the answer with if comes in chapter 5.
print("You said yes:", cleaned in ["y", "yes"])

# Sample run:
# Do you want to continue? (yes/no)   YES
# You said yes: True