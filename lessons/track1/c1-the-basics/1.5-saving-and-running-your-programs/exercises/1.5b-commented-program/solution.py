# convert.py
# Converts a temperature from degrees Celsius to degrees Fahrenheit.
# Run it, type a number, and it prints the converted value.

celsius = float(input("Temperature in Celsius: "))
fahrenheit = celsius * 9 / 5 + 32   # standard formula: multiply by 9/5, then add 32
print(celsius, "C =", fahrenheit, "F")

# Sample run:
# Temperature in Celsius: 100
# 100.0 C = 212.0 F