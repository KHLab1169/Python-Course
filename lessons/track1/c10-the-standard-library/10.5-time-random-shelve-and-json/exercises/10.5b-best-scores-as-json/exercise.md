# Best scores as JSON

Start from the JSON text '{"Ada": 120, "Ben": 90}', load it with json.loads, ask for a name and points, keep each player's best score, and print the scores with json.dumps(scores, sort_keys=True).

## Hints

- json.loads(text) turns JSON text into a dictionary; json.dumps(data) turns it back into text.
- Keep the best score with max(points, scores.get(name, 0)), so a missing player starts at 0.
- Print json.dumps(scores, sort_keys=True) so the names come out in order.

## Explanation

JSON is plain text, which is why it is a popular way to store and send data. It only holds basic types such as dictionaries, lists, strings and numbers, and dictionary keys always come back as strings. Chapter 11 writes this text to a file so the scores survive between runs.
