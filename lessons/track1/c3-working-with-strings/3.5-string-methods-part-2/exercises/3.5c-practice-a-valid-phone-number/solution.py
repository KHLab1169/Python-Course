raw = input("Phone: ")
digits = raw.strip().replace(" ", "").replace("-", "")
print(digits.isdigit() and len(digits) == 10)
