# Template letter

Write a template with {name} and {item} placeholders and fill it for three customers stored as dictionaries.

## Hints

- Write the letter once as a template with {name} and {item} placeholders.
- Make one dictionary per customer, each with the keys 'name' and 'item'.
- Call template.format_map() once for each customer dictionary and print the result.

## Explanation

One template and several dictionaries means the wording lives in one place, so a change to the letter is made once. Every dictionary must have every key the template uses. In chapter 5 you will put the customers in a list and loop over it instead of repeating the print line.
