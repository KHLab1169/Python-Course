import os
print("Current folder:", os.getcwd())
print("Home folder:   ", os.path.expanduser("~"))
print("Contents:", os.path.basename(os.getcwd()))
