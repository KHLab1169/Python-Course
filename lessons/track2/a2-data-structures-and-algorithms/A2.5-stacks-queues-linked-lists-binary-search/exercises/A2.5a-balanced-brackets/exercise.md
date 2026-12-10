# Balanced brackets

Validate strings of ()[]{} with a stack. Include ten test strings.

## Hints

- Push every opening bracket onto a stack.
- On a closing bracket, the top of the stack must be its matching opener; a dict like {')': '(', ...} makes the check one line.
- Fail if the stack is empty when you need to pop, and succeed only if it is empty at the end.

## Explanation

The most recent unclosed bracket must close first, which is exactly last in, first out. The two easy-to-miss failures are a closer with nothing on the stack and openers left over at the end. Ignoring every other character lets the same function check real code.
