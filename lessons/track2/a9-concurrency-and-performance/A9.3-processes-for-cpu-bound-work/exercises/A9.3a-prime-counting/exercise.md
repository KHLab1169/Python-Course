# Prime counting

Count primes under 2 million sequentially and with ProcessPoolExecutor. Tabulate speedup by worker count.

Count with a function count_range((lo, hi)), which returns how many primes there are from lo up to, but not including, hi. Start the processes under if __name__ == "__main__".

## Hints

- Write count_range((lo, hi)) that counts primes in a range, and check it sequentially first. That number is your reference answer.
- Split the range into many chunks (32, say), not one per worker: larger numbers take longer to test, so equal-sized halves give one worker more work.
- Time ProcessPoolExecutor with 1, 2 and 4 workers, sum the chunk counts, assert the total matches, and print a table next to os.cpu_count().

## Explanation

Each process has its own GIL, so primes are tested on several cores at once. Speedup stops at the number of cores: on a 2-core machine, 4 workers are no faster than 2, and 1 worker is slower than plain sequential code because of process start-up and pickling. The demo uses 400,000 instead of 2,000,000 to keep the run short; with the larger limit the start-up cost matters less and the speedup gets closer to the core count. Times vary by machine.

## Checklist

- Count primes under 2 million sequentially and with ProcessPoolExecutor
- The parallel count equals the sequential reference count
- The range is split into many chunks, not one per worker, and runs from an if __name__ == '__main__' block
- Tabulate speedup by worker count
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
