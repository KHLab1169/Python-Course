# tip.py: split a restaurant bill, tip included
# Run it with: python tip.py

bill = 86.40
tip_percent = 15
people = 3

tip = bill * tip_percent / 100
total = bill + tip
each = total / people

print("Tip:", round(tip, 2))
print("Total:", round(total, 2))
print("Each person pays:", round(each, 2))