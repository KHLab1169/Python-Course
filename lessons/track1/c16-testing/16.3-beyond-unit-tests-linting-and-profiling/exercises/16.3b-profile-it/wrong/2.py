# profile_me.py: three jobs; which one is slow?
import cProfile
import pstats
import timeit

def make_numbers(n):
    return list(range(n))

def count_primes(numbers):
    count = 0
    for n in numbers:
        if n < 2:
            continue
        is_prime = True
        for d in range(2, n):            # checks every divisor: slow on purpose
            if n % d == 0:
                is_prime = False
                break
        if is_prime:
            count += 1
    return count

def total(numbers):
    return sum(numbers)

def main():
    numbers = make_numbers(5000)
    print("Primes:", count_primes(numbers))
    print("Total:", total(numbers))

# 1. Find the slowest function with cProfile.
cProfile.run("main()", "profile.out")
stats = pstats.Stats("profile.out")
stats.sort_stats("cumulative").print_stats(6)   # the 6 most expensive entries

# 2. Compare two ways of building a list with timeit.
def with_loop():
    result = []
    for i in range(1000):
        result.append(i * i)
    return result

def with_comprehension():
    return list(i * i for i in range(1000))

print("loop:         ", round(timeit.timeit(with_loop, number=2000), 3), "seconds")
print("comprehension:", round(timeit.timeit(with_comprehension, number=2000), 3), "seconds")

# Sample run (times vary from computer to computer):
# Primes: 669
# Total: 12497500
#          10 function calls in 0.120 seconds
#    ncalls  tottime  percall  cumtime  percall filename:lineno(function)
#         1    0.119    0.119    0.119    0.119 profile_me.py:10(count_primes)
#         1    0.000    0.000    0.000    0.000 profile_me.py:7(make_numbers)
# loop:          0.104 seconds
# comprehension: 0.124 seconds
#
# count_primes takes nearly all the time, so it is the only function worth optimising.
