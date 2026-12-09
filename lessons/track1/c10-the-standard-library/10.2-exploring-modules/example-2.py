from pathlib import Path
import sys

Path("tools.py").write_text('''
__all__ = ["greet"]

def greet(name):
    return f"Hello, {name}"

def helper():
    return "internal"

def _secret():
    return "hidden"
''')
sys.path.insert(0, ".")

namespace = {}
exec("from tools import *", namespace)
print(sorted(k for k in namespace if not k.startswith("__")))

from tools import helper              # direct imports still work
print(helper())