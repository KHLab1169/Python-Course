# Profile card

Store a person's name, city and age in a dictionary and print a profile card using format_map.

## Hints

- Store the name, city and age in one dictionary with the keys 'name', 'city' and 'age'.
- Write a template string with {name}, {city} and {age} where each value should appear. A triple-quoted string lets it span several lines.
- Call template.format_map(person) and print the result. A width such as {name:<15} keeps the right edge of the card straight.

## Explanation

format_map looks up each placeholder name as a key in the dictionary. A typo in a placeholder, such as {nmae}, raises KeyError naming the missing key. If a value is longer than its width, it pushes the border out instead of being cut off.
