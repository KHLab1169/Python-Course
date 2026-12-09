import math

width = 4.2      # metres
height = 2.6
coats = 2
litre_covers = 10          # square metres per litre

area = width * height * coats
litres = area / litre_covers
tins = math.ceil(litres / 2.5)      # paint comes in 2.5 litre tins; you cannot buy part of a tin

print("Area to cover:", round(area, 1), "m²")
print("Paint needed:", round(litres, 2), "litres")
print("Tins to buy:", tins)