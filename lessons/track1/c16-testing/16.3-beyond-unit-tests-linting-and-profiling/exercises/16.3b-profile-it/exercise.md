# Profile it

Use cProfile to find the slowest function in a small program, and timeit to compare two ways of building a list.

## Hints

- cProfile.run('main()') runs your program and records how long each function takes. Save it to a file and print it with pstats sorted by 'cumulative'.
- Look at the cumtime column: the function with the biggest number (other than main itself) is where the time goes.
- For the second part, write two small functions that build the same list and time each with timeit.timeit(func, number=2000).

## Explanation

The profile shows that count_primes uses almost all the time while making the list and adding it up are nearly free, so only that one function deserves attention. timeit runs each version many times to smooth out noise. Never guess which part is slow; programmers are wrong about this surprisingly often.
