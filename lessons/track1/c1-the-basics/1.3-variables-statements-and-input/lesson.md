# Variables, statements and input

Naming values with variables, the difference between an expression and a statement, and reading text from the user with input(). Converting text to numbers with int() and float().

## Idea

A **variable** is a name that refers to a value. `price = 4.5` creates the name `price` and attaches it to the value `4.5`. Afterwards, wherever you write `price`, Python uses `4.5`. Assigning again moves the name to a new value. Picture a sticky label you can peel off one box and put on another.

Two kinds of line appear in every program. An **expression** produces a value: `price * 2`. A **statement** does something: `price = 4.5` creates a variable, `print(...)` shows text. At the `>>>` prompt the value of an expression is shown; an assignment shows nothing because it is a statement.

`input()` lets a program ask the user something. It shows a prompt, waits for the user to type and press Enter, and gives back what they typed **as text**, even if they typed digits. To do arithmetic with it, convert it with `int()` for whole numbers or `float()` for decimals. Forgetting this step is the single most common beginner bug.

## How

- Assign with `=`: the right side is worked out first, then the name on the left is attached to the result.
- Names may contain letters, digits and `_`, must not start with a digit, and are case-sensitive (`Total` and `total` differ). Use clear lower-case words joined by underscores: `hours_worked`.
- `x = x + 1` reads as "work out x + 1, then make x refer to that". `x += 1` is the short form.
- `input("Prompt: ")` returns a string. `int(text)` and `float(text)` turn text into numbers, and raise a ValueError if the text is not a number.
- `str(number)` goes the other way, which you need to join a number onto text with `+`.
- `round(x, 2)` rounds a number to two decimal places, which is handy for money: `round(7.6499, 2)` is `7.65`.

## Common mistakes

**Doing maths on `input()` directly.** `input("Age: ") + 1` raises a TypeError. Convert first: `int(input("Age: ")) + 1`.

**Using `int()` on a decimal.** `int("2.5")` raises a ValueError. Use `float()` when the user might type a decimal point.

**Confusing `=` with `==`.** `=` assigns a value; `==` asks whether two values are equal.

**Using a name before it exists.** Python runs top to bottom, so a variable must be assigned on an earlier line, or you get a NameError.

## Key points

- `name = value` attaches a name to a value; assigning again moves the name.
- Expressions produce values; statements do things.
- `input()` always returns text: convert it with `int()` or `float()` before doing arithmetic.
- Use `str()` to join a number to text with `+`, or pass several values to `print` with commas.
