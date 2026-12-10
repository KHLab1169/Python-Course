import math as m                 # m is now a short name for the math module
print(m.sqrt(16))                # 4.0
print(round(m.pi, 3))            # 3.142

from math import sqrt, pi        # bring two names straight into this program
print(sqrt(81))                  # no "math." needed
print(round(pi * 2, 3))