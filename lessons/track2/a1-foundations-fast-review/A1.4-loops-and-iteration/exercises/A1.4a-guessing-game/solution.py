import random


def hint(guess, secret):
    if guess < secret:
        return "Higher"
    if guess > secret:
        return "Lower"
    return "Correct"


def play(secret, tries=7):
    attempts = 0
    while attempts < tries:
        text = input(f"Guess ({tries - attempts} left): ").strip()
        if not text.isdigit():
            print("Enter a whole number from 1 to 100.")
            continue  # invalid input does not cost a try
        attempts += 1
        result = hint(int(text), secret)
        if result == "Correct":
            print(f"Got it in {attempts} {'try' if attempts == 1 else 'tries'}!")
            return attempts
        print(result)
    print(f"Out of tries. The number was {secret}.")
    return None


if __name__ == "__main__":
    assert hint(10, 50) == "Higher" and hint(90, 50) == "Lower" and hint(50, 50) == "Correct"
    play(random.randint(1, 100))