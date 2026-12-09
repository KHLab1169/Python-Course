from datetime import date

entry = input("What did you do today? ")

# Append mode keeps old entries and creates the file the first time
diary = open("diary.txt", "a")
diary.write(f"{date.today()}: {entry}\n")
diary.close()

# Read the whole diary back
diary = open("diary.txt")
print("Your diary so far:")
print(diary.read())
diary.close()

# Sample run:
# What did you do today? Learned file modes
# Your diary so far:
# 2026-10-31: Learned file modes