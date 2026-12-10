# Even numbers

Write a generator that yields even numbers forever and use it to print the first ten.

## Hints

- Start a counter at 0 and loop forever with while True:.
- Inside the loop, yield the counter and then add 2.
- Take the first ten values with next() in a loop, or with itertools.islice(evens(), 10).

## Explanation

while True would freeze an ordinary function, but a generator pauses at every yield, so it only does as much work as you ask for. A common mistake is calling list(evens()), which tries to collect an endless sequence and never finishes; always limit how many values you take.
