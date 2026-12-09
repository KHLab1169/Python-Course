def describe(temp_c):
    if temp_c < 0:
        return "freezing"
    elif 0 <= temp_c < 15:
        return "cool"
    elif temp_c < 25:
        return "mild"
    else:
        return "hot"

for t in (-5, 0, 18, 31):
    print(t, describe(t))

print(bool(""), bool("0"), bool([]), bool(0.0), bool(None))
name = ""
print(name or "anonymous")