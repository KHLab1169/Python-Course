import math                          # gives us math.pi

radius = 7.5
area = math.pi * radius ** 2         # pi times radius squared
circumference = 2 * math.pi * radius # 2 times pi times radius

# round(number, 2) keeps two decimal places
print("Area:", round(area, 2))
print("Circumference:", round(circumference, 2))