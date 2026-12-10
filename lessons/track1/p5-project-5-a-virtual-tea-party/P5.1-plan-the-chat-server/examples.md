# Examples for P5.1

## Worked example: Doing several things while waiting

All three drinks start at once, and each finishes when its wait is over. A chat server works the same way: while one person is thinking about what to type, the others are still served.

## Example 1: Several tasks waiting at once

All three start at once, and each finishes as its wait ends, so coffee is ready first. The total time is about the longest wait, not the sum, because waiting tasks do not block each other. A chat server's clients wait for typing in exactly the same way.

## Example 2: An echo server that serves two clients together

Quinn is answered straight away even though Sam connected first and is still typing: the server never waits on one client while others are ready. `gather` returns the replies in the order the clients were listed.
