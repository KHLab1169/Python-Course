from datetime import date

entry = input("What did you do today? ")

diary = open("diary.txt", "w")
diary.write(f"{date.today()}: {entry}\n")
diary.close()

diary = open("diary.txt")
print("Your diary so far:")
print(diary.read())
diary.close()
