# Practice: Scores as JSON text

Write scores_to_json(scores) and scores_from_json(text).

Specification:
- scores_to_json returns the dictionary as JSON text, with indent=2, sort_keys=True and ensure_ascii=False.
- scores_from_json returns the dictionary in the JSON text, or an empty dictionary when the text is empty (or only spaces).

Examples:
- scores_to_json({"ben": 3, "ada": 5}) gives text whose first lines are { and then   "ada": 5,
- scores_from_json("{\"ada\": 5}") returns {"ada": 5}

Edge cases: scores_from_json("") returns {}; names with accents such as "Zoé" survive the round trip and stay readable in the text.

## Hints

- json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False) gives readable, stable JSON text.
- json.loads(text) turns JSON text back into a dictionary.
- json.loads fails on empty text, so check text.strip() first and return {} when it is empty.

## Explanation

Sorted keys and indentation make the text readable and stable, so two saves of the same scores are identical. ensure_ascii=False keeps accented names readable instead of escaping them. Chapter 11 writes this text to a file, so the scores survive between runs.
