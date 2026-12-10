rate = 0.15                      # global: readable everywhere

def with_tax(price):
    total = price * (1 + rate)   # total is local; rate is read from the global scope
    return round(total, 2)

print(with_tax(100))

counter = 0
def broken_increment():
    counter = counter + 1        # counter is local here, so reading it fails
    return counter

# Calling broken_increment() would stop the program with:
# UnboundLocalError: cannot access local variable 'counter' where it is not associated with a value

def increment(value):
    return value + 1             # the clean fix: pass in, return out

counter = increment(counter)
print(counter)