# Examples for A10B.5

## Worked example: Keeping a trace of every failure

retain-on-failure records a trace for every test but keeps only the ones that fail, so passing runs leave nothing behind. The trace viewer shows each action, a snapshot of the page before and after it, the console and the network calls. The [chromium] in the test name tells you which browser ran it.

## Example 1: A failing test leaves a trace and a screenshot behind

The assertion failed with a message showing the expected and actual text, and pytest-playwright saved a trace zip and a screenshot for that test only. Opening the zip with `playwright show-trace` would show the page's DOM at each step, the console and the network, exactly as CI saw it.

## Example 2: A CI job that keeps the evidence

`--with-deps` installs the Linux libraries the browser needs on a fresh runner. The upload step only runs when something failed, attaching the traces and screenshots to the run; a teammate downloads them and replays the failure locally with `playwright show-trace`.
