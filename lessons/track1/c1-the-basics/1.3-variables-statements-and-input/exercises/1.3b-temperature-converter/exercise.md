# Temperature converter

Ask for a temperature in Celsius and print it in Fahrenheit using F = C * 9 / 5 + 32.

## Hints

- Read the temperature with input() and convert it with float(), because temperatures can have decimals.
- Write the formula exactly as given, using * for multiply and / for divide.
- Store the result in a variable called fahrenheit, then print both temperatures.

## Explanation

Python follows the usual order of operations, so the multiplication and division happen before adding 32. Using int() instead of float() would crash as soon as someone types a decimal like 21.5.
