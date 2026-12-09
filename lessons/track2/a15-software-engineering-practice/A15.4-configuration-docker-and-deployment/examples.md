# Examples for A15.4

## Worked example: Settings from the environment, checked at start-up

The same code runs on a laptop, in CI and in production; only the environment differs, so settings such as database addresses and secrets come from environment variables, not from the code (the 'config' rule of the Twelve-Factor App). Reading them once at start-up into a frozen object, and refusing to start when something is missing (a real program passes os.environ), turns a confusing failure at 3 a.m. into a clear message at deploy time.

## Example 1: A small, cache-friendly image for a web service

Each instruction makes a layer, and a rebuild reuses layers until the first one whose input changed. Copying only requirements.txt before installing means a code edit skips the 14-second install. The process runs as an ordinary user, and the database address arrives with -e at run time, so the same image works in every environment.

## Example 2: A health check that tells the truth

A health endpoint that always answers 200 tells the platform nothing. This one checks the thing the service cannot work without and returns 503 when it is broken, which is the signal load balancers and orchestrators use to stop sending traffic, restart the instance or roll back a deploy.
