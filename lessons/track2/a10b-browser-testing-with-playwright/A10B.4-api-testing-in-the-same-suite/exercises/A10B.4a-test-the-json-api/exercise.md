# Test the JSON API

Cover GET on an empty guestbook, a successful POST (201 and the stored entry), trimming of spaces, a missing message (400, and nothing stored) and a body that is not JSON.

## Hints

- Add the api fixture from the worked example to conftest.py. The autouse reset fixture still runs, so every test starts with an empty list.
- data= with a dict is sent as JSON. To send something that is not JSON, pass a string and set headers={"Content-Type": "text/plain"}.
- After a refused POST, GET the list again and check it is still empty. The status code alone does not prove nothing was stored.

## Explanation

Most of an app's rules can be tested at this layer, about 100 times faster than through a browser. Checking the stored state after an error is the habit that matters most: an API that answers 400 but saves the data anyway is a classic bug. The not-JSON case confirms the server handles rubbish input instead of crashing with a 500.

## Checklist

- Cover GET on an empty guestbook, a successful POST (201 and the stored entry), trimming of spaces, a missing message (400, and nothing stored) and a body that is not JSON
- After each refused POST, a GET shows nothing was stored
- A body that isn't JSON gets a 400, not a server error
- The code is split into functions with clear names, and has no leftover debug prints
