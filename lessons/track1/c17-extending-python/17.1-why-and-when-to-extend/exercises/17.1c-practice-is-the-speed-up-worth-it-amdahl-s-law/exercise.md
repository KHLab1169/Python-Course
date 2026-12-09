# Practice: Is the speed-up worth it? Amdahl's law

Before rewriting part of a program in C or Rust, estimate what you will gain. If a fraction p of the run time is spent in the part you speed up by a factor s, Amdahl's law gives the whole program's speed-up: 1 / ((1 - p) + p / s).

Specification:
- speedup(p, s) returns that number. p must be from 0 to 1 and s greater than 0; otherwise raise ValueError.
- worth_it(p, s, goal) returns True if speedup(p, s) is at least goal.
- best_possible(p) returns the speed-up if that part took no time at all: 1 / (1 - p), or float('inf') when p is 1.

Examples:
- speedup(0.5, 2) returns 1.333... (halving half the work saves a quarter)
- speedup(0.9, 10) returns 5.263...
- best_possible(0.9) returns 10.0

## Hints

- Write the formula exactly: 1 / ((1 - p) + p / s). The part you do not touch still takes 1 - p of the old time.
- Check the inputs first: not 0 <= p <= 1 or s <= 0 means raise ValueError.
- best_possible is the same formula with p / s gone; handle p == 1 separately to avoid dividing by zero.

## Explanation

Amdahl's law is why measuring comes before extending: if the profiler says 20% of the time is in the loop you want to write in C, even an infinitely fast version only makes the program 1.25 times faster. The part you do not optimise sets the ceiling. That is also why parallel code (lesson A09 in Track 2) stops scaling: the serial part becomes the bottleneck.
