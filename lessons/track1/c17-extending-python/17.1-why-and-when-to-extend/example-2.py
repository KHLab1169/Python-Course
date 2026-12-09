import timeit

setup = "nums = list(range(100_000))"
loop = """
total = 0
for n in nums:
    total += n
"""
builtin = "total = sum(nums)"

t_loop = timeit.timeit(loop, setup=setup, number=50)
t_sum = timeit.timeit(builtin, setup=setup, number=50)
print("sum() faster than a Python loop:", t_sum < t_loop)

words = ["tea"] * 10_000
t_plus = timeit.timeit("s = ''\nfor w in words: s += w", globals={"words": words}, number=50)
t_join = timeit.timeit("''.join(words)", globals={"words": words}, number=50)
print("join() faster than += in a loop:", t_join < t_plus)