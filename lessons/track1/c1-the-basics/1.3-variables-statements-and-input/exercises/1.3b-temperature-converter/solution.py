# Read a temperature; float() allows decimals such as 21.5
celsius = float(input("Temperature in Celsius: "))

# The conversion formula, written with Python's operators
fahrenheit = celsius * 9 / 5 + 32

# Show the answer
print(celsius, "degrees Celsius is", fahrenheit, "degrees Fahrenheit.")

# Sample run:
# Temperature in Celsius: 21.5
# 21.5 degrees Celsius is 70.7 degrees Fahrenheit.