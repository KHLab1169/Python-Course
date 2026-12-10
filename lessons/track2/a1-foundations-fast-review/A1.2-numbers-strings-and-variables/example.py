title = "  the zen of python  "
clean = title.strip().title()
print(clean, len(clean))
print(clean[4:7], clean[-6:], clean[::2])

price = 1234.5
print(f"{price:,.2f} | {price:>12.1f} | {0.256:.1%}")
print(17 // 5, 17 % 5, -17 // 5)

word = "python"
# word[0] = "P" would fail: strings are immutable
word = "P" + word[1:]
print(word)