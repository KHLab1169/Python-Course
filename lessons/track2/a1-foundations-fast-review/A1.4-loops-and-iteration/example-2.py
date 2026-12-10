attempts = iter(["wrong", "nope", "hunter2", "extra"])
tries = 0
while True:
    guess = next(attempts)
    tries += 1
    if guess == "hunter2":
        print(f"logged in after {tries} tries")
        break

def first_multiple(numbers, n):
    for x in numbers:
        if x % n == 0:
            print(f"first multiple of {n}: {x}")
            break
    else:
        print(f"no multiple of {n}")

first_multiple([7, 11, 21, 30], 3)
first_multiple([7, 11, 13], 3)