# Ask for two numbers, then do arithmetic with them
hours = float(input("Hours worked: "))      # input() gives text; float() turns it into a number
rate = float(input("Pay per hour: "))
pay = hours * rate                          # a statement that stores a result in a variable
print("You earned", pay)