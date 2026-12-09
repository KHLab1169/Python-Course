# Weekly challenge: How long is the drive?

This challenge mixes chapter 1: input, int(), // and %, and printing several values.

Write a program that reads a distance in kilometres and an average speed in km/h, then prints how long the drive takes in whole hours and minutes (drop any leftover seconds).

Input: two lines, the distance and the speed, both whole numbers.

Output: one line in exactly this form: 2 h 30 min

Examples:
- 150 and 60 print 2 h 30 min
- 100 and 100 print 1 h 0 min

Edge cases: a short trip, 5 km at 60 km/h, prints 0 h 5 min.

## Hints

- Work in minutes first: the trip takes distance * 60 / speed minutes.
- Use // so you keep whole minutes only.
- Then split the minutes the same way as lesson 1.2: minutes // 60 hours, minutes % 60 left over.

## Explanation

Converting to the smallest unit first, then splitting with // and %, is the pattern from lesson 1.2's making-change example. Dividing hours directly gives 2.5, which you would still have to turn into 30 minutes.
