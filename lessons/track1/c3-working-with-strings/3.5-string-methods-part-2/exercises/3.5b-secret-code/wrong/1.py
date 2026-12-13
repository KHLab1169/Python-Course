encode = str.maketrans("aeio", "4310")
decode = str.maketrans("aeio", "4310")
message = "hello python learner"
coded = message.translate(encode)
print("Encoded:", coded)
print("Decoded:", coded.translate(decode))
