import os

# Set up two sample files so the program runs anywhere
sample = open("poem.txt", "w")
sample.write("Roses are red,\nviolets are blue.\n")
sample.close()
picture = open("dot.png", "wb")
picture.write(bytes([137, 80, 78, 71, 13, 10, 26, 10]) + bytes(50))  # PNG header plus padding
picture.close()

# Copy the text file
source = open("poem.txt")
text = source.read()
source.close()
target = open("poem_copy.txt", "w")
target.write(text)
target.close()

# Copy the "image" byte for byte
source = open("dot.png", "rb")
data = source.read()
source.close()
target = open("dot_copy.png", "wb")
target.write(data)
target.close()

print("Text copy size:  ", os.path.getsize("poem_copy.txt"), "bytes")
print("Binary copy size:", os.path.getsize("dot_copy.png"), "bytes")

check = open("dot_copy.png", "rb")
print("Identical:", check.read() == data)
check.close()