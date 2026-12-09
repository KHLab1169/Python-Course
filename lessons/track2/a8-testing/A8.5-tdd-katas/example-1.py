def roman(n):
    """After cycle 1 this was `return "I"`, after cycle 2 `return "I" * n`."""
    numerals = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"),
                (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
    out = ""
    for value, symbol in numerals:
        while n >= value:
            out += symbol
            n -= value
    return out

cycles = [
    ("1: simplest case", 1, "I"),
    ("2: repetition", 3, "III"),
    ("3: a new symbol", 5, "V"),
    ("4: subtraction", 4, "IV"),
    ("5: combinations", 14, "XIV"),
    ("6: generalise the table", 1994, "MCMXCIV"),
]
for name, n, expected in cycles:
    result = roman(n)
    print(f"cycle {name:24} roman({n}) == {expected!r}: {'green' if result == expected else 'RED'}")