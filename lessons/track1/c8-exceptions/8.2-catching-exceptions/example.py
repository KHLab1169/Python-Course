values = ["10", "0", "ten", "4"]

for text in values:
    try:
        result = 100 / int(text)
        print(f"100 / {text} = {result}")
    except ValueError:
        print(f"{text!r} is not a number")
    except ZeroDivisionError as err:
        print(f"{text!r}: cannot divide ({err})")

print("All values handled; the program did not crash.")