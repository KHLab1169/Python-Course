# Prototyping and flexibility

Why Python suits trying ideas quickly, writing a rough version first, and improving it in small steps.

## Idea

Python is especially good for **prototyping**: building a rough, working version of an idea quickly to see whether it is worth pursuing. There is no compile step, the standard library covers a lot, and the interactive interpreter lets you try each step as you write it. A first version that works in ten lines teaches you more about a problem than a day of planning.

The trick is to accept that the first version is rough, then improve it in **small steps**, checking that it still works after each one. Change one thing, run it, commit it. Each step is easy to understand and easy to undo, and you always have something working. This is far safer than a big rewrite, where everything breaks at once and you cannot tell which change caused which problem.

Good next steps usually follow a pattern: move hard-coded values into variables or settings (lesson 19.2), turn chunks of code into named functions, handle bad input, add tests for the parts you rely on, and replace `print` debugging with logging (lesson 19.3). Stop when the program is good enough for its purpose: not every script needs to become an application.

## How

- Start with the smallest version that does something useful, even if it is ugly.
- Improve in small steps: one change, run it, keep it working.
- Typical steps: name things clearly, extract functions, handle errors, add tests, move settings out of the code.
- Keep each step small enough to describe in one sentence (a good commit message).
- Use version control (git) so every working step can be recovered.
- Decide when it is good enough; polish has a cost.

## Common mistakes

**Designing everything before writing any code.** You learn what the problem really is by building a first version.

**Big-bang rewrites.** Changing ten things at once makes failures impossible to trace. One step at a time.

**Never cleaning up the prototype.** If people will rely on it, add functions, error handling and tests before it grows further.

**Polishing code nobody needs.** Stop when it does its job well enough.

## Key points

- Build a rough working version first; it teaches you about the problem.
- Improve in small, tested steps, keeping the program working after each one.
- Typical steps: clearer names, functions, error handling, tests, settings, logging.
- Know when good enough is enough.
