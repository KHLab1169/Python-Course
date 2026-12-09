# Age in days

Ask the user for their age in years with input() and print roughly how many days old they are. Remember that input() gives you text.

## Hints

- input("How old are you? ") shows a question and gives back whatever the user types, as text.
- Wrap the input() call in int() so you can do arithmetic with the answer.
- Multiply the age by 365 and print it along with some words, separating the parts with commas inside print().

## Explanation

input() hands back text such as "30", and int() turns it into the number 30 so it can be multiplied. Forgetting int() is the classic mistake: "30" * 365 would repeat the text 365 times instead of multiplying.
