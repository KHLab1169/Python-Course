# Even or odd

Using only %, print expressions that tell you whether 1234 and 999 are even. Then write 255 as a hexadecimal and a binary literal and confirm both equal 255.

## Hints

- A number is even when dividing by 2 leaves nothing over.
- So look at the result of number % 2: 0 means even, 1 means odd.
- Hexadecimal literals start with 0x and binary literals start with 0b. Print them and Python shows them in ordinary decimal.

## Explanation

1234 % 2 is 0, so 1234 is even; 999 % 2 is 1, so 999 is odd. 0xFF and 0b11111111 are just two other ways of writing 255, and print() always shows numbers in decimal. A frequent mistake is writing 0xFF as a string in quotes, which makes it text rather than a number.
