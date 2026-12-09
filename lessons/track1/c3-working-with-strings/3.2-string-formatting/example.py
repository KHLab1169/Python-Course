name = "Mina"
score = 87.456

# f-string: put expressions inside {} in a string that starts with f
print(f"{name} scored {score:.1f} points")

# format(): the {} slots are filled by the arguments in order
print("{} scored {:.1f} points".format(name, score))

# the older % style, still common in older code
print("%s scored %.1f points" % (name, score))