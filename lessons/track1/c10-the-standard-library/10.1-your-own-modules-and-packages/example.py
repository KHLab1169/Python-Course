# --- temperature.py ---
"""Small helpers for temperatures."""


def c_to_f(celsius):
    """Convert Celsius to Fahrenheit."""
    return celsius * 9 / 5 + 32


# This block runs only when you start temperature.py directly,
# not when another program imports it.
if __name__ == "__main__":
    print("Testing c_to_f:", c_to_f(100))

# --- main.py ---
import temperature                  # finds temperature.py in the same folder

print(temperature.c_to_f(21))
print("Module name inside main.py:", __name__)
print("Module name of the import:", temperature.__name__)