# Validation

Reject duplicate names and malformed phone numbers with clear messages. Bad input must not crash it.

## Hints

- Write validation as functions that return an error message or None, so add_contact can report the first problem it finds.
- Check duplicates case-insensitively: compare name.lower() against each stored name's lowercase form.
- For phones, keep digits, allow a few separator characters, reject anything else and check the digit count. Catch EOFError and KeyboardInterrupt around input so Ctrl+D or Ctrl+C exits cleanly.

## Explanation

Returning an error string instead of printing inside add_contact keeps the logic testable and lets the menu decide how to show it. Normalising phones to digits means '(514) 555-0100' and '514.555.0100' are stored the same way. Catching EOFError and KeyboardInterrupt means piped input ending or Ctrl+C ends the program politely instead of with a traceback.
