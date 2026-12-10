from pathlib import Path
import sys

Path("temperature.py").write_text('''
"""Small helpers for temperatures."""
print("  temperature.py is being loaded")

def c_to_f(celsius):
    return celsius * 9 / 5 + 32

if __name__ == "__main__":
    print("  running my own tests:", c_to_f(100) == 212)
''')
sys.path.insert(0, ".")

import temperature
import temperature                     # second import: not loaded again
print(temperature.c_to_f(30))
print(temperature.__name__, "|", temperature.__doc__)