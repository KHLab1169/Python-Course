def ask_int(prompt, lo, hi):
    while True:
        text = input(prompt)
        try:
            value = int(text)
        except ValueError:
            print(f"'{text}' is not a whole number.")
            continue
        return value


if __name__ == "__main__":
    age = ask_int("Age (0-130): ", 0, 130)
    print("You entered", age)
