# Ticket price

Ask for an age. Children under 12 and seniors 65 and over pay half price. Print the price of a 14 dollar ticket using one combined condition.

## Hints

- Read the age with int(input(...)).
- Half price applies when age < 12 or age >= 65. Join the two tests with or.
- Start with price = 14 and divide it by 2 inside the if. Print it with :.2f.

## Explanation

or is true when either side is true, which matches 'children or seniors'. A common mistake is writing age < 12 or >= 65; each side of or must be a complete comparison.
