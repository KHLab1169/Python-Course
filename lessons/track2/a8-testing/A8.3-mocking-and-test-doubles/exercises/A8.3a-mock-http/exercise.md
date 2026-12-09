# Mock HTTP

Test a function that calls requests.get by patching it. Assert on arguments and cover the timeout path.

## Hints

- Patch the name your module looks up, not where it was defined: the target is "github.requests.get", because github.py does import requests and calls requests.get.
- Build a fake response with Mock(status_code=200) and set response.json.return_value to the payload you want.
- For the timeout path, set mock_get.side_effect = requests.Timeout. Use assert_called_once_with to check both the URL and the timeout argument.

## Explanation

Patching replaces requests.get only for the duration of the test, so the suite never touches the network and runs in milliseconds. Asserting on the call arguments catches a real bug class: forgetting timeout= means one slow server can hang your program forever. The most common mistake is patching "requests.get" while the code under test imported the function with from requests import get; patch where the name is used.

## Checklist

- Test a function that calls requests.get by patching it
- Assert on arguments and cover the timeout path
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
