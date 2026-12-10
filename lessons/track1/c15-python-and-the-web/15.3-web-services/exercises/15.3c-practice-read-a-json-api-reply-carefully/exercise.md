# Practice: Read a JSON API reply carefully

Data from a web service can be missing fields or have the wrong types. Write the function that turns a weather API reply into the few values your program needs, and refuses bad data clearly.

Specification: summarise(text) takes the reply body (a JSON string) shaped like {"city": "Oslo", "days": [{"min": -3, "max": 2}, ...]} and returns a dict {"city": ..., "low": ..., "high": ...} with the lowest min and the highest max over all days.
- Raise ValueError with a message if the text is not valid JSON, if city is missing or not a string, if days is missing or empty, or if any day lacks a numeric min or max.
- Numbers may be int or float (but True and False are not numbers here).

Example: summarise('{"city": "Oslo", "days": [{"min": -3, "max": 2}, {"min": -5, "max": 4}]}') returns {"city": "Oslo", "low": -5, "high": 4}.

## Hints

- Catch json.JSONDecodeError around json.loads and raise ValueError instead.
- Check each field with isinstance before using it: isinstance(data, dict), isinstance(city, str), a non-empty list for days.
- In Python, True is an int (isinstance(True, int) is True), so reject bool before accepting int or float.

## Explanation

An API reply is input from outside your program, so it gets the same suspicion as anything a user types: a server under load returns an HTML error page, a new API version renames a field. Turning every such problem into one exception type with a clear message means the caller needs a single except ValueError, and the error says what was wrong rather than surfacing as a KeyError three functions later. The bool check is a real Python quirk: JSON true becomes True, which is an int.
