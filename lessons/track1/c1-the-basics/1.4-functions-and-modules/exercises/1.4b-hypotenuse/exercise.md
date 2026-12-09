# Hypotenuse

Ask for the two shorter sides of a right triangle and print the longest side using math.sqrt. Then try math.hypot and compare.

## Hints

- Ask for each side with input() and convert with float().
- The longest side is the square root of (a squared plus b squared).
- math.sqrt(a ** 2 + b ** 2) and math.hypot(a, b) should give the same answer.

## Explanation

math.sqrt needs the whole sum inside its brackets, so the squares are added before the square root is taken. math.hypot exists because this calculation is so common. Writing math.sqrt(a ** 2) + b ** 2 by accident puts the bracket in the wrong place and gives a very different number.
