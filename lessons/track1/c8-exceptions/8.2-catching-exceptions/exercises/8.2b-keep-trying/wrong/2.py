text = input("Enter a whole number: ")
try:
    number = int(text)
except ValueError:
    print(f"{text!r} is not a whole number. Try again.")
print(f"Thanks! Double that is {number * 2}.")
