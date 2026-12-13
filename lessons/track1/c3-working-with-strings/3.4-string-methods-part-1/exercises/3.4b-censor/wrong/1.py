sentence = "Darn it, the DARN printer jammed again. darn!"
banned = "darn"
stars = "*" * len(banned)
print(sentence.replace(banned, stars))
