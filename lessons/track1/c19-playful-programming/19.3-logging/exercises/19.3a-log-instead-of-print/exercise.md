# Log instead of print

Replace the print calls in one of your programs with logging calls at suitable levels.

## Hints

- Call logging.basicConfig(level=logging.INFO, format=...) once at the top, then create log = logging.getLogger(__name__).
- Replace each print with the call that matches how serious it is: log.debug for details, log.info for normal progress, log.warning for something odd, log.error for failures.
- Use %s or %d placeholders with the values as extra arguments, e.g. log.info('Average is %.1f', result). Change the level to DEBUG to see the hidden messages.

## Explanation

The messages stay in the code permanently; changing one word in basicConfig decides how much you see. Passing values as arguments instead of building an f-string means the text is only built if the message is actually shown. A common mistake is calling basicConfig after the first log message, when it is too late to take effect.
