sentence = "Darn it, the DARN printer jammed again. darn!"
banned = "darn"
censored = (sentence.replace(banned, "***")
                    .replace(banned.title(), "***")
                    .replace(banned.upper(), "***"))
print(censored)
