# Examples for 2.2

## Worked example: Slices with start, end and step

A slice [start:end] includes start but stops just before end, so letters[2:5] gives three characters. Leaving out start or end means from the beginning or to the end. A step of 2 takes every second item, and a step of -1 walks backwards.

## Example 1: Taking parts of a date and a word

The year, month and day are pulled out by position. `filename[-3:]` gives the last three characters, the file type. A word that equals its reverse is a palindrome. A step of 3 from position 1 gives b, e and h.

## Example 2: Slices are copies and fit together

Changing the slice did not change `nums`, because a slice is a new list. A slice past the end just stops, and a slice whose start is after its end is empty (unless the step is negative).
