f = open("diary.txt", "w", encoding="utf-8")
f.write("Mon: started the Python course\n")
f.close()

f = open("diary.txt", "a", encoding="utf-8")
f.write("Tue: finished chapter 2 ✔\n")
f.close()

f = open("diary.txt", encoding="utf-8")
print(f.read())
f.close()

try:
    open("diary.txt", "x")
except FileExistsError:
    print("'x' mode refused: the file already exists")

f = open("diary.txt", "w", encoding="utf-8")
f.close()
f = open("diary.txt", encoding="utf-8")
print("after reopening with 'w':", repr(f.read()))
f.close()