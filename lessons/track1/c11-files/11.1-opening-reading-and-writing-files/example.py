# "w" creates the file, or empties it if it already exists
f = open("notes.txt", "w")
f.write("first line\n")
f.write("second line\n")
f.close()

# "a" adds to the end and keeps what is already there
f = open("notes.txt", "a")
f.write("third line\n")
f.close()

# No mode means "r": read text
f = open("notes.txt")
print(f.read())
f.close()

# "rb" reads raw bytes instead of text
f = open("notes.txt", "rb")
print(f.read(5))
f.close()