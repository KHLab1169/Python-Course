# At the >>> prompt you could type just the expressions: the interpreter shows each value by itself.
# In a program nothing is shown unless you print() it.

print(17 / 5)                    # true division always gives a float: 3.4
print(17 // 5)                   # floor division keeps the whole part: 3
print(17 % 5)                    # the remainder: 2
print((17 // 5) * 5 + 17 % 5)    # 3 fives make 15, plus 2 left over, gives back 17

# Output:
# 3.4
# 3
# 2
# 17