# Square with doctest

Write square(x) with doctest examples, including one that fails at first, then fix the code.

## Hints

- Write the docstring first, with several >>> lines and the answer you expect under each one.
- Start with a deliberately wrong body such as return x * 2 and run the file with doctest.testmod() at the bottom. Notice which examples fail.
- Change the body to return x * x and run again. Include a negative number and a float in your examples.

## Explanation

doctest compares the printed result of each example with the text you wrote under it. The wrong version passed square(2) by coincidence, which is exactly why one example is never enough. Watch out for spacing: doctest compares text, so 2.25 and 2.250 count as different.
