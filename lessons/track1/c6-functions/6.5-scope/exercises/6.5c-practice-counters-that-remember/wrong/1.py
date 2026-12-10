count = 0
def make_counter(start=0, step=1):
    def counter():
        global count
        count += step
        return start + count
    return counter
