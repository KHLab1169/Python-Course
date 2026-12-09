print(type((42)))      # brackets alone only group: this is just the int 42
print(type((42,)))     # the comma is what makes a tuple

t = tuple([1, 2, 3])   # list to tuple
print(t)
print(list(t))         # and back to a list

# Output:
# <class 'int'>
# <class 'tuple'>
# (1, 2, 3)
# [1, 2, 3]