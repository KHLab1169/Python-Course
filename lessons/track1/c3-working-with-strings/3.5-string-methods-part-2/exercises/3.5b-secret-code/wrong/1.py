encode = str.maketrans("aeio", "4310")
decode = str.maketrans("aeio", "4310")
message = "hello python learner"
secret = message.translate(encode)
print("Encoded:", secret)
print("Decoded:", secret.translate(decode))
