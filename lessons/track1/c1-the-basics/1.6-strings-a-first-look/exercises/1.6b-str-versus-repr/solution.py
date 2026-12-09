s = "Hello,\nworld!"
print(s)            # print() turns \n into a real line break
print(repr(s))      # repr() shows how you would type it, \n included

print("C:\new\table")    # \n becomes a new line and \t a tab: the path is broken
path = r"C:\new\table"   # r"..." keeps every backslash as it is
print(path)

# Output:
# Hello,
# world!
# 'Hello,\nworld!'
# C:
# ew	able
# C:\new\table