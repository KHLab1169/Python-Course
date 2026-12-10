while True:
    text = input("Enter a whole number: ")
    try:
        number = int(text)
        break                    # only reached when int() worked
    except ValueError:
        print(f"{text!r} is not a whole number. Try again.")

print(f"Thanks! Double that is {number * 2}.")

# Sample run:
#   Enter a whole number: abc
#   'abc' is not a whole number. Try again.
#   Enter a whole number: 4.5
#   '4.5' is not a whole number. Try again.
#   Enter a whole number: 7
#   Thanks! Double that is 14.