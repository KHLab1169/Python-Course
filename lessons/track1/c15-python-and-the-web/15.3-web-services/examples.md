# Examples for 15.3

## Worked example: Calling a JSON web service with requests

To try this, put a user.json file in a folder and run python -m http.server 8000 there. response.json() turns the JSON text into dictionaries and lists. The same code works with real services, for example https://jsonplaceholder.typicode.com/users/1. Install requests with pip install requests.

## Example 1: Calling a JSON API (served locally for this example)

A tiny Flask service stands in for a real weather API so the example runs without the internet. `params` builds the `?city=...` part safely. `raise_for_status` turns the 404 into an exception, and the error body is still readable JSON.

## Example 2: Errors, timeouts and API keys

Port 9 has nothing listening, so the request fails with a ConnectionError and the function returns a clear message instead of crashing. The last line shows how `params` encodes accents and spaces correctly in the URL. The key comes from an environment variable, with a placeholder when it is not set.
