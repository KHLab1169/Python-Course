sentence = "Darn it, the DARN printer jammed again. darn!"
banned = "darn"
stars = "*" * len(banned)        # same length as the banned word

# replace only matches exact text, so handle the three common spellings
censored = (sentence.replace(banned, stars)
                    .replace(banned.title(), stars)
                    .replace(banned.upper(), stars))
print(censored)