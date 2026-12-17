# Error handling

Handle a feed that is down or not valid XML without crashing.

Keep the function `headlines(url)` from P4.2a. For a feed that fails, it prints one line that names the feed and returns an empty list. Any other error still stops the program.

## Hints

- Put the download and the parsing inside one try block, with separate except clauses for URLError, TimeoutError and ET.ParseError.
- In each except clause, print a short message that names the feed and the problem, then return an empty list so the caller can carry on.
- Test all three cases: a good feed, an address where nothing is listening (port 9 on 127.0.0.1), and a file that is not valid XML.

## Explanation

Catching only the errors you expect means a typo in your own code still shows a full traceback, while a dead feed just prints one line and the program moves on. URLError has a reason attribute with the short cause; getattr with a default handles TimeoutError, which does not. This file reuses demo_server.py from P4.2a for the --demo run.

## Checklist

- Handle a feed that is down or not valid XML without crashing
- A feed that is down, an address with nothing listening, and invalid XML each print one line naming the feed
- Only those errors are caught, so a bug in your own code still shows a traceback
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
