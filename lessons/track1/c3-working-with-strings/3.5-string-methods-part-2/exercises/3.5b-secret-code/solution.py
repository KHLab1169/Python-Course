encode = str.maketrans("aeio", "4310")   # a->4, e->3, i->1, o->0
decode = str.maketrans("4310", "aeio")   # the same pairs, reversed

message = "hello python learner"
secret = message.translate(encode)
print("Encoded:", secret)
print("Decoded:", secret.translate(decode))