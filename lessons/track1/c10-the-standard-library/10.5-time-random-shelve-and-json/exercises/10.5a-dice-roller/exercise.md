# Dice roller

Roll two dice 1000 times with random and count how often each total appears.

## Hints

- random.randint(1, 6) rolls one die. Add two rolls together for the total.
- Keep a dictionary that maps each total (2 to 12) to how many times it came up. counts.get(total, 0) + 1 avoids a KeyError.
- Loop over range(2, 13) to print the totals in order. A bar of # characters, one per 10 rolls, makes the pattern easy to see.

## Explanation

Seven comes up most often because more pairs of dice add up to 7 than to any other total. Your numbers will differ on every run since the rolls are random. Rolling one die with randint(2, 12) instead of two dice is a common mistake: it makes every total equally likely.
