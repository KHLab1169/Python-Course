points = [(0, 0), (3, 4), (-2, 5)]   # a list holding three (x, y) tuples

# Print each point by its position (loops, which do this for you, come in chapter 5)
print(points[0])
print(points[1])
print(points[2])

print(points[1][0])    # the x of the second point: 3

# The line that tries to change a tuple, now a comment so the program runs:
# points[1][0] = 10
# TypeError: 'tuple' object does not support item assignment
# Tuples cannot be changed once made. To move a point, replace the whole tuple.
