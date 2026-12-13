entry = input("What did you do today? ")

diary = open("diary.txt", "a")
diary.write(entry + "\n")
diary.close()

diary = open("diary.txt")
print("Your diary so far:")
print(diary.read())
diary.close()
