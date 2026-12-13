def ask_int(prompt, lo, hi):
    while True:
        text = input(prompt)
        value = int(text)
        if lo <= value <= hi:
            return value
        print(f"Enter a number from {lo} to {hi}.")


if __name__ == "__main__":
    age = ask_int("Age (0-130): ", 0, 130)
    print("You entered", age)
