name = input("What is your name? ")
age = int(input("How old are you? "))     # input() gives text, int() makes it a whole number
next_year = age + 1
print("Hello,", name)
print("Next year you will be", next_year)
print("That is " + str(next_year * 12) + " months old.")