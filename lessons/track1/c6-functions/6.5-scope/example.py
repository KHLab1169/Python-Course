total = 100          # a global name

def show_total():
    print('reading the global:', total)    # reading a global is fine

def make_multiplier(factor):
    def multiply(n):
        return n * factor     # remembers factor from the outer function
    return multiply

show_total()
double = make_multiplier(2)
triple = make_multiplier(3)
print(double(5), triple(5))