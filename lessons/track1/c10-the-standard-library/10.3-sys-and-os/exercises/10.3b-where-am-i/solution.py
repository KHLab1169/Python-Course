import os

print("Current folder:", os.getcwd())
print("Home folder:   ", os.path.expanduser("~"))

print("Contents:")
for name in sorted(os.listdir(".")):
    # Mark folders with a slash so they stand out
    marker = "/" if os.path.isdir(name) else ""
    print("  " + name + marker)