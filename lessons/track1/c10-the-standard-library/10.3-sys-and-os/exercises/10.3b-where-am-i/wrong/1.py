import os
print("Current folder:", os.getcwd())
print("Home folder:   ", "~")
for name in sorted(os.listdir(".")):
    print("  " + name)
