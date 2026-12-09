def fahrenheit(celsius):
    """Convert a temperature from Celsius to Fahrenheit."""
    return celsius * 9 / 5 + 32

def show_fahrenheit(celsius):
    print(celsius * 9 / 5 + 32)

hot = fahrenheit(30)
print("30 °C is", hot, "°F")
print("Above 80 °F?", fahrenheit(30) > 80)

result = show_fahrenheit(30)
print("show_fahrenheit returned", result)
print(fahrenheit.__doc__)