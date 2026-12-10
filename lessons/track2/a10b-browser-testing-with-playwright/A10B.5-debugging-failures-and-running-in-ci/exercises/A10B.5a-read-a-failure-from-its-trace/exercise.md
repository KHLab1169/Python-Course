# Read a failure from its trace

Turn on traces and screenshots for failing tests in pytest.ini, make one test fail on purpose, open its trace and write down which step failed, what the page showed and what you would fix.

## Hints

- Put the options in pytest.ini under addopts, so every run uses them without anyone remembering the flags.
- Break a test on purpose by expecting the wrong text, and give that expect() a timeout of 2000 so you do not wait 5 seconds.
- In the trace viewer, click the failed step (marked in red), then look at the Before and After tabs and the Call tab. Note what the page actually showed.

## Explanation

The point of a trace is to decide quickly whether the app or the test is wrong, without rerunning anything. Here the network call and the snapshot both show the app did its job, so the expectation was the bug. In a real failure, the same three places (failed step, snapshot, network) usually tell the story.

## Checklist

- Turn on traces and screenshots for failing tests in pytest.ini, make one test fail on purpose, open its trace and write down which step failed, what the page showed and what you would fix
- You could explain each point out loud to someone else
