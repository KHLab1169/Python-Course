import sys

squares_list = [n * n for n in range(1_000_000)]
squares_gen = (n * n for n in range(1_000_000))
print("list size in bytes over a million:", sys.getsizeof(squares_list) > 1_000_000)
print("generator size in bytes under 500:", sys.getsizeof(squares_gen) < 500)
print(sum(n * n for n in range(1_000_000)))

checked = []
def is_big(n):
    checked.append(n)
    return n > 100

print(any(is_big(n) for n in [5, 50, 500, 5000, 50000]), "after checking", checked)