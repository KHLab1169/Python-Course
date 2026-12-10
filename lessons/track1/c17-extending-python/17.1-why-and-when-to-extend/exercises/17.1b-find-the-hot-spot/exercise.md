# Find the hot spot

Profile a program that does three different jobs and say which one deserves optimising.

## Hints

- Put each job in its own function and call them all from main(), so the profile can tell them apart.
- Run cProfile.run('main()', 'file.prof') and print it with pstats sorted by 'cumulative'. The function with the largest cumtime under main is the hot spot.
- Fix only that function, then profile again to prove the fix worked.

## Explanation

The profile shows one function, the list-based duplicate check, using most of the time, because 'w not in seen' rereads the whole list for every word. Replacing it with a dictionary, which finds keys instantly, fixes the problem in one line. This is the usual outcome: the hot spot is fixed with a better idea, not with C.
