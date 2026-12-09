stock = {'apple': 3, 'pear': 0}

class OutOfStock(Exception):
    pass

def buy(item):
    pass  # raise OutOfStock when the count is zero
