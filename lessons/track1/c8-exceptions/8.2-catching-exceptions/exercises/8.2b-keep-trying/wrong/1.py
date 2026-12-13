while True:
    text = input("Enter a whole number: ")
    try:
        number = float(text)
        break
    except ValueError:
        print(f"{text!r} is not a whole number. Try again.")
print(f"Thanks! Double that is {number * 2}.")
